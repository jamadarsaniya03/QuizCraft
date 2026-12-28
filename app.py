
from flask import Flask, render_template, request, redirect, url_for, session
from models import Deck
from storage import load_decks, save_result, load_progress
from api import fetch_questions
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quizcraft-week4-secret-key"


def get_deck_data():
    """Load all available quiz decks."""
    return load_decks()


@app.route("/")
def home():
    """Display available quiz decks."""
    decks = get_deck_data()
    return render_template("home.html", decks=decks)


@app.route("/start/<deck_name>", methods=["POST"])
def start_quiz(deck_name):
    """Start a quiz and initialize its session."""
    decks = get_deck_data()

    selected = next(
        (deck for deck in decks if deck["name"] == deck_name),
        None
    )

    if selected is None:
        return redirect(url_for("home"))

    session.clear()
    session["player"] = request.form.get("player", "").strip() or "Guest"
    session["deck"] = selected["name"]
    session["questions"] = selected["questions"]
    session["current"] = 0
    session["score"] = 0
    session["wrong_answers"] = []

    return redirect(url_for("play"))


@app.route("/online", methods=["GET", "POST"])
def online_quiz():
    """Fetch questions from the Open Trivia Database."""
    if request.method == "POST":
        try:
            amount = int(request.form.get("amount", 5))
        except ValueError:
            amount = 5

        amount = max(5, min(amount, 10))
        difficulty = request.form.get("difficulty", "easy")

        questions = fetch_questions(amount, difficulty)

        if not questions:
            return render_template(
                "online.html",
                error="Unable to fetch questions. Please try again."
            )

        session.clear()
        session["player"] = request.form.get("player", "").strip() or "Guest"
        session["deck"] = "Online Quiz"
        session["questions"] = questions
        session["current"] = 0
        session["score"] = 0
        session["wrong_answers"] = []

        return redirect(url_for("play"))

    return render_template("online.html")


@app.route("/play", methods=["GET", "POST"])
def play():
    """Display and process one question at a time."""
    questions = session.get("questions")

    if not questions:
        return redirect(url_for("home"))

    current = session.get("current", 0)

    if request.method == "POST":
        if current >= len(questions):
            return redirect(url_for("results"))

        user_answer = request.form.get("answer", "").strip()
        question = questions[current]

        correct_answer = question["answer"]

        if user_answer.casefold() == correct_answer.strip().casefold():
            session["score"] = session.get("score", 0) + 1
        else:
            session["wrong_answers"] = session.get("wrong_answers", []) + [{
                "question": question["text"],
                "your_answer": user_answer,
                "correct_answer": correct_answer
            }]

        session["current"] = current + 1

        if session["current"] >= len(questions):
            return redirect(url_for("results"))

        return redirect(url_for("play"))

    return render_template(
        "play.html",
        question=questions[current],
        number=current + 1,
        total=len(questions)
    )


@app.route("/results")
def results():
    """Display final score and save quiz progress once."""
    questions = session.get("questions")

    if not questions:
        return redirect(url_for("home"))

    if session.get("saved", False):
        return render_template(
            "results.html",
            player=session["player"],
            deck=session["deck"],
            score=session["score"],
            total=len(questions),
            percentage=round(session["score"] / len(questions) * 100, 2),
            wrong_answers=session.get("wrong_answers", [])
        )

    score = session.get("score", 0)
    total = len(questions)
    percentage = round(score / total * 100, 2)

    result = {
        "player": session.get("player", "Guest"),
        "deck": session.get("deck", "Quiz"),
        "score": score,
        "total": total,
        "percentage": percentage,
        "date": datetime.now().isoformat()
    }

    save_result(result)
    session["saved"] = True

    return render_template(
        "results.html",
        player=result["player"],
        deck=result["deck"],
        score=score,
        total=total,
        percentage=percentage,
        wrong_answers=session.get("wrong_answers", [])
    )


@app.route("/stats")
def stats():
    """Display attempts and best scores for all players."""
    progress = load_progress()
    return render_template("stats.html", progress=progress)


if __name__ == "__main__":
    app.run(debug=True)

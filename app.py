
from flask import Flask, render_template, request, redirect, url_for, session
from storage import load_decks, save_result, load_progress
from api import fetch_questions
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quizcraft-week4-secret-key"


@app.route("/")
def home():
    decks = load_decks()
    return render_template("home.html", decks=decks)


@app.route("/start/<deck_name>", methods=["POST"])
def start_quiz(deck_name):
    decks = load_decks()

    selected_deck = next(
        (deck for deck in decks if deck["name"] == deck_name),
        None
    )

    if selected_deck is None:
        return redirect(url_for("home"))

    questions = selected_deck["questions"]

    if not questions:
        return redirect(url_for("home"))

    session.clear()
    session["player"] = request.form.get("player", "").strip() or "Guest"
    session["deck"] = selected_deck["name"]
    session["questions"] = questions
    session["current"] = 0
    session["score"] = 0
    session["wrong_answers"] = []
    session["saved"] = False

    return redirect(url_for("play"))


@app.route("/online", methods=["GET", "POST"])
def online_quiz():
    if request.method == "POST":
        try:
            amount = int(request.form.get("amount", 5))
        except (ValueError, TypeError):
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
        session["saved"] = False

        return redirect(url_for("play"))

    return render_template("online.html")


@app.route("/play", methods=["GET", "POST"])
def play():
    questions = session.get("questions")

    if not questions:
        return redirect(url_for("home"))

    current = session.get("current", 0)

    if current >= len(questions):
        return redirect(url_for("results"))

    if request.method == "POST":
        user_answer = request.form.get("answer", "").strip()
        question = questions[current]
        correct_answer = question["answer"]

        if " ".join(user_answer.split()).casefold() == \
                " ".join(correct_answer.split()).casefold():
            session["score"] = session.get("score", 0) + 1
        else:
            wrong_answers = session.get("wrong_answers", [])
            wrong_answers.append({
                "question": question["text"],
                "your_answer": user_answer,
                "correct_answer": correct_answer
            })
            session["wrong_answers"] = wrong_answers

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
    questions = session.get("questions")

    if not questions:
        return redirect(url_for("home"))

    if session.get("current", 0) < len(questions):
        return redirect(url_for("play"))

    score = session.get("score", 0)
    total = len(questions)
    percentage = round((score / total) * 100, 2)

    if not session.get("saved", False):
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
        player=session.get("player", "Guest"),
        deck=session.get("deck", "Quiz"),
        score=score,
        total=total,
        percentage=percentage,
        wrong_answers=session.get("wrong_answers", [])
    )


@app.route("/stats")
def stats():
    progress = load_progress()
    return render_template("stats.html", progress=progress)


if __name__ == "__main__":
    app.run(debug=True)

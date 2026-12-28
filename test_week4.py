
import json

from models import Question
import storage
from api import convert_api_question


def test_answer_checking_with_extra_spaces():
    question = Question("What is Python?", "programming language")

    assert question.check("  PROGRAMMING   LANGUAGE  ") is True


def test_multiple_choice_answer_checking():
    question = Question(
        "Which option is correct?",
        "B",
        ["Option A", "Option B", "Option C", "Option D"]
    )

    assert question.check(" b ") is True
    assert question.check("A") is False


def test_loading_quiz_deck(tmp_path, monkeypatch):
    sample_data = {
        "decks": [
            {
                "name": "Python",
                "questions": [
                    {
                        "text": "What is Python?",
                        "answer": "A",
                        "choices": ["Language", "Animal"]
                    }
                ]
            }
        ]
    }

    deck_file = tmp_path / "decks.json"
    deck_file.write_text(json.dumps(sample_data), encoding="utf-8")

    monkeypatch.setattr(storage, "DECK_FILE", str(deck_file))

    decks = storage.load_decks()

    assert len(decks) == 1
    assert decks[0]["name"] == "Python"
    assert len(decks[0]["questions"]) == 1


def test_api_question_conversion():
    sample_api_data = {
        "question": "What is 2 &amp; 2?",
        "correct_answer": "4",
        "incorrect_answers": ["3", "5", "6"]
    }

    question = convert_api_question(sample_api_data)

    assert question["text"] == "What is 2 & 2?"
    assert len(question["choices"]) == 4
    assert "4" in question["choices"]

    correct_index = question["choices"].index("4")
    correct_letter = chr(65 + correct_index)

    assert question["answer"] == correct_letter

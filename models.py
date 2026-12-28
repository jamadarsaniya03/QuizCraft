
from datetime import datetime
import random


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, answer):
    
    user_answer = " ".join(answer.split()).casefold()
    correct_answer = " ".join(self.answer.split()).casefold()

    return user_answer == correct_answer


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                q["text"],
                q["answer"],
                q.get("choices")
            )
            for q in questions
        ]


class QuizSession:
    def __init__(self, deck, player_name):
        self.deck = deck
        self.player_name = player_name

    def run(self):
        questions = self.deck.questions.copy()
        random.shuffle(questions)

        score = 0
        total = len(questions)

        print("\n===== " + self.deck.name + " QUIZ =====")

        for number, q in enumerate(questions, start=1):
            print(f"\nQuestion {number}: {q.text}")

            if q.choices:
                for i, choice in enumerate(q.choices):
                    letter = chr(65 + i)
                    print(f"{letter}) {choice}")

                user_answer = input("Enter option (A/B/C/D): ")

            else:
                user_answer = input("Your answer: ")

            if q.check(user_answer):
                print("Correct answer!")
                score += 1
            else:
                print("Wrong answer!")
                print("Correct Answer:", q.answer)

        percentage = (score / total * 100) if total else 0

        result = {
            "player": self.player_name,
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "percentage": round(percentage, 2),
            "date": datetime.now().isoformat()
        }

        print("\n===== QUIZ RESULT =====")
        print("Player:", self.player_name)
        print("Deck:", self.deck.name)
        print("Score:", score, "/", total)
        print("Percentage:", f"{percentage:.2f}%")

        return result

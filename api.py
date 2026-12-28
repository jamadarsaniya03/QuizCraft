
import requests
import random
import html

API_URL = "https://opentdb.com/api.php"


def convert_api_question(item):
    """Convert one Open Trivia API result into a QuizCraft question."""
    question_text = html.unescape(item["question"])
    correct_answer = html.unescape(item["correct_answer"])

    incorrect_answers = [
        html.unescape(answer)
        for answer in item["incorrect_answers"]
    ]

    choices = incorrect_answers + [correct_answer]
    random.shuffle(choices)

    correct_index = choices.index(correct_answer)
    correct_letter = chr(65 + correct_index)

    return {
        "text": question_text,
        "answer": correct_letter,
        "choices": choices
    }


def fetch_questions(amount, difficulty=None):
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty.lower()

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if data.get("response_code") != 0:
            print("No questions available. Please try again.")
            return []

        return [
            convert_api_question(item)
            for item in data.get("results", [])
        ]

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        return []

    except requests.exceptions.ConnectionError:
        print("Internet connection unavailable.")
        print("You can continue using local quiz decks.")
        return []

    except requests.exceptions.RequestException as error:
        print("API error:", error)
        return []

    except (ValueError, KeyError, TypeError):
        print("Unexpected API response.")
        return []


if __name__ == "__main__":
    print("Testing Open Trivia API...")

    questions = fetch_questions(5)

    print("\nTotal Questions:", len(questions))

    for i, question in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {question['text']}")

        for index, choice in enumerate(question["choices"]):
            print(f"{chr(65 + index)}) {choice}")

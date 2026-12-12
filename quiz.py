
import random

# Step 1: Load questions from text file
def load_questions(path):
    questions = []

    with open(path, "r") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            if "|" not in line:
                print(f"Warning: Invalid line {line_number} skipped.")
                continue

            question, answer = line.split("|", 1)

            if not question.strip() or not answer.strip():
                print(f"Warning: Empty question or answer on line {line_number}.")
                continue

            questions.append({
                "question": question.strip(),
                "answer": answer.strip()
            })

    return questions


# Step 2: Ask a question
def ask_question(q):
    print("\n" + q["question"])
    user_answer = input("Your answer: ").strip().lower()

    correct_answer = q["answer"].strip().lower()

    if user_answer == correct_answer:
        print("Correct answer!")
        return True
    else:
        print("Wrong answer!")
        return False


# Step 3: Start quiz
def start_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions found!")
        return

    random.shuffle(questions)

    print("\n===== Welcome to QuizCraft =====")
    print("Total available questions:", len(questions))

    while True:
        try:
            total = int(input("\nHow many questions do you want to answer? "))

            if 1 <= total <= len(questions):
                break
            else:
                print("Please enter a valid number.")

        except ValueError:
            print("Please enter a number.")

    score = 0
    wrong_answers = []

    # Step 4: Ask selected questions
    for q in questions[:total]:
        if ask_question(q):
            score += 1
        else:
            wrong_answers.append(q)

    # Step 5: Display final result
    percentage = (score / total) * 100

    print("\n===== QUIZ RESULT =====")
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Final Score:", f"{percentage:.2f}%")

    # Step 6: Show incorrect answers
    if wrong_answers:
        print("\n===== REVIEW WRONG ANSWERS =====")

        for q in wrong_answers:
            print("Question:", q["question"])
            print("Correct Answer:", q["answer"])

    # Step 7: Play again
    while True:
        again = input("\nPlay again? (y/n): ").strip().lower()

        if again == "y":
            start_quiz()
            break
        elif again == "n":
            print("Thank you for playing QuizCraft!")
            break
        else:
            print("Please enter y or n.")


# Main program
if __name__ == "__main__":
    start_quiz()

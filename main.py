
from models import Deck, QuizSession
from storage import load_decks, save_result, get_player_stats, save_online_deck
from api import fetch_questions


def show_menu():
    print("\n========== QUIZCRAFT ==========")
    print("1. Choose Deck")
    print("2. Play Quiz")
    print("3. View My Stats")
    print("4. Online Quiz")
    print("5. Quit")
    print("===============================")


def main():
    print("Welcome to QuizCraft!")

    player_name = input("Enter your name: ").strip()

    if not player_name:
        player_name = "Guest"

    deck_data = load_decks()

    decks = [
        Deck(item["name"], item["questions"])
        for item in deck_data
    ]

    selected_deck = None

    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ").strip()

        # Choose a deck
        if choice == "1":
            print("\nAvailable Decks:")

            for i, deck in enumerate(decks, start=1):
                print(f"{i}. {deck.name}")

            try:
                number = int(input("Choose a deck number: "))

                if 1 <= number <= len(decks):
                    selected_deck = decks[number - 1]
                    print("Selected Deck:", selected_deck.name)
                else:
                    print("Invalid deck number.")

            except ValueError:
                print("Please enter a valid number.")

        # Play local quiz
        elif choice == "2":
            if selected_deck is None:
                print("Please choose a deck first.")
                continue

            session = QuizSession(selected_deck, player_name)
            result = session.run()

            save_result(result)
            print("Your progress has been saved!")

        # View statistics
        elif choice == "3":
            stats = get_player_stats(player_name)

            print(f"\n===== {player_name}'s STATISTICS =====")

            if not stats:
                print("No quiz attempts yet.")

            else:
                for deck_name, data in stats.items():
                    print("\nDeck:", deck_name)
                    print("Total Attempts:", data["attempts"])
                    print(
                        "Best Score:",
                        f'{data["best_score"]:.2f}%'
                    )

        # Online quiz
        elif choice == "4":
            try:
                amount = int(input("Enter number of questions (5-10): "))

                if not 5 <= amount <= 10:
                    print("Please enter a number between 5 and 10.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            difficulty = input(
                "Choose difficulty (easy/medium/hard): "
            ).strip().lower()

            if difficulty not in ["easy", "medium", "hard"]:
                print("Invalid difficulty. Please try again.")
                continue

            print("\nFetching questions from Open Trivia Database...")

            online_questions = fetch_questions(amount, difficulty)

            if not online_questions:
                print("Online quiz unavailable.")
                print("You can continue using your local quiz decks.")
                continue

            online_deck = Deck("Online Quiz", online_questions)

            session = QuizSession(online_deck, player_name)
            result = session.run()

            save_result(result)
            print("Your online quiz progress has been saved!")

            # Save online questions as a local deck
            save_choice = input(
                "\nDo you want to save these questions as a new deck? (yes/no): "
            ).strip().lower()

            if save_choice == "yes":
                deck_name = input("Enter a name for this deck: ").strip()

                if deck_name:
                    saved = save_online_deck(
                        deck_name,
                        online_questions
                    )

                    if saved:
                        decks.append(Deck(deck_name, online_questions))
                else:
                    print("Deck name cannot be empty.")

        # Quit
        elif choice == "5":
            print("Thank you for using QuizCraft!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

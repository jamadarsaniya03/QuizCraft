
import json
import os

DECK_FILE = "decks.json"
PROGRESS_FILE = "progress.json"


def load_decks():
    with open(DECK_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["decks"]


def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        save_progress({})
        return {}

    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(progress):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_result(result):
    progress = load_progress()

    player = result["player"]
    deck = result["deck"]

    if player not in progress:
        progress[player] = {}

    if deck not in progress[player]:
        progress[player][deck] = {
            "attempts": 0,
            "best_score": 0,
            "history": []
        }

    stats = progress[player][deck]

    stats["attempts"] += 1
    stats["best_score"] = max(
        stats["best_score"],
        result["percentage"]
    )

    stats["history"].append(result)

    save_progress(progress)


def get_player_stats(player):
    progress = load_progress()
    return progress.get(player, {})


def save_online_deck(deck_name, questions):
    data = {"decks": load_decks()}

    # Check whether the deck name already exists
    for deck in data["decks"]:
        if deck["name"].lower() == deck_name.lower():
            print("A deck with this name already exists.")
            return False

    # Add the new online deck
    data["decks"].append({
        "name": deck_name,
        "questions": questions
    })

    with open(DECK_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Online questions saved successfully!")
    return True

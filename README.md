
# QuizCraft - Terminal Quiz Game

## About
QuizCraft is a beginner-level Python quiz application
that reads questions from a text file and checks user answers.

## Features
- Loads questions from questions.txt
- Random question order
- Checks answers
- Displays final score and percentage
- Reviews incorrect answers
- Play again option

## Technologies Used
- Python
- File Handling
- Functions
- Lists and Dictionaries
- Loops and Conditional Statements
- Random Module

## How to Run

1. Download or clone this repository.
2. Open the project folder.
3. Run the command:

   python quiz.py

## Project Structure

QuizCraft/
  quiz.py
  questions.txt
  README.md


# QuizCraft - Python Quiz Application

## About
QuizCraft is a Python-based terminal quiz application
that allows users to play quizzes from different subject decks.

## Week 2 Features
- Multiple quiz decks
- Object-oriented programming
- Question, Deck and QuizSession classes
- Multiple-choice questions
- Typed-answer questions
- JSON-based progress storage
- Separate player statistics
- Attempts and best score tracking

## Technologies
- Python
- OOP
- JSON
- File Handling
- Random Module

## Project Files
- main.py
- models.py
- storage.py
- decks.json
- progress.json (automatically created)

## How to Run
1. Open the project folder.
2. Run:

   python main.py

3. Enter your name.
4. Choose a quiz deck.
5. Play and check your statistics.


## Week 3 - Import Questions from a Free API

### Overview
Integrated the Open Trivia Database (OpenTDB) API into QuizCraft to fetch online multiple-choice questions.

### Features
- Fetches 5–10 questions from OpenTDB.
- Supports Easy, Medium, and Hard difficulty.
- Displays four shuffled answer choices.
- Decodes HTML entities in questions and answers.
- Handles API errors, connection errors, and timeouts.
- Saves online quiz results in player progress.
- Allows users to save online questions as new local decks.
- Saved decks remain available after restarting the application.

### Technologies Used
- Python
- Requests Library
- REST API
- JSON
- Open Trivia Database API

### Installation
Install the required library:

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

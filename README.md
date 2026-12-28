# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python-based quiz application developed as part of my **SkillMe Remote Python Internship**. It helps users practice quizzes through a terminal-based application and a web-based interface built using Flask.

## 🚀 Features

### Week 1 – Terminal Quiz
- Load questions from a text file.
- Shuffle questions randomly.
- Calculate quiz scores.
- Review incorrect answers.
- Replay the quiz.

### Week 2 – Classes, Decks and Saved Progress
- Create and manage quiz decks.
- Use Python classes for questions, decks and quiz sessions.
- Save quiz progress using JSON.
- Track attempts and best scores.

### Week 3 – Open Trivia Database API Integration
- Fetch multiple-choice questions from the Open Trivia Database API.
- Select quiz difficulty.
- Shuffle answer options.
- Handle API errors and connection issues.
- Save online questions as local quiz decks.

### Week 4 – Web Quiz with Flask and Testing
- Developed a browser-based quiz application using Flask.
- Display one question at a time.
- Manage quiz sessions using Flask sessions.
- Display final quiz scores and percentages.
- Review incorrect answers with correct answers.
- Save quiz results in `progress.json`.
- Track player attempts and best scores.
- Added responsive CSS styling.
- Implemented automated testing using pytest.

## 🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- JSON
- Requests
- Pytest
- Open Trivia Database API

## 📁 Project Structure

```text
QuizCraft/
│
├── app.py
├── main.py
├── models.py
├── storage.py
├── api.py
├── quiz.py
├── test_api.py
├── test_week4.py
├── questions.txt
├── decks.json
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── home.html
│   ├── online.html
│   ├── play.html
│   ├── results.html
│   └── stats.html
│
└── static/
    └── style.css
```

## ⚙️ Installation and Setup

Clone the repository:

```bash
git clone https://github.com/jamadarsaniya03/QuizCraft.git
```

Open the project folder:

```bash
cd QuizCraft
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

### Flask Web Application

```bash
python -m flask --app app run
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

### Terminal-Based Quiz

```bash
python main.py
```

## 🧪 Run Tests

Execute the following command:

```bash
python -m pytest -v
```

### Test Results

**4 Tests Passed Successfully**

1. Answer checking with extra spaces and different cases.
2. Multiple-choice answer checking.
3. Quiz deck loading.
4. API question conversion using sample JSON data.

## 📸 Screenshots

Add screenshots of the following pages:

- Home Page
- Online Quiz Page
- Quiz Question Page
- Results Page
- Statistics Page

## 🎓 Internship

**Internship:** SkillMe Remote Python Internship

**Project:** QuizCraft – Flashcard & Quiz Trainer

**Developer:** Saniya Naushad Jamadar

## 🔗 GitHub Repository

https://github.com/jamadarsaniya03/QuizCraft

---

*This project demonstrates my learning and practical implementation of Python programming, object-oriented programming, API integration, Flask web development, and software testing.*

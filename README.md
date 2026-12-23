# Quiz Project

A Django-based Quiz System where quiz creators can create quizzes, add questions, set timers, and share them with quiz takers. Quiz takers can attempt quizzes once, and results are shown upon completion.

## Note: 
I am not a frontend developer and if you are , you are welcomed in here to show your art
## Features

- User authentication (signup/login)
- Quiz creators can:
  - Create, edit, and delete quizzes
  - Add unlimited questions (4 answer choices per question)
  - Set a timer for the quiz
  - View quiz results in the dashboard
- Quiz takers can:
  - Take a quiz (only once)
  - View their results (correct answers highlighted)
  - See a countdown timer during the quiz

## Installation

1. **Clone the repository**:
   ```sh
   git clone https://github.com/Alirezz2030/quiz.git
   cd  path (QuizProject)

2.Create a virtual environment (optional but recommended):
    
    python -m venv venv
# To activate the virtual enviroment :
# On macOS/Linux
    source venv/bin/activate  
# On Windows
    venv\Scripts\activate  

# 3.Install dependencies:
    pip install -r requirements.txt
#  4.Apply migrations:
    python manage.py migrate



5. Run the development server:
6. ```sh
    python manage.py runserver

6. Access the application:
    Open http://127.0.0.1:8000/ in your browser.



# Usage:

Sign up as a user
Create a quiz and add questions
Share the quiz link with participants
Quiz takers can attempt the quiz once, and results are displayed after completion.
Technologies Used
Backend: Django, CBVs (Class-Based Views)
Frontend: Bootstrap, HTML, CSS
Database: SQLite (default), PostgreSQL (optional)
Authentication: Django's built-in user model


# Contributing :

Feel free to fork the repo, make changes, and submit a pull request. Contributions are welcome!

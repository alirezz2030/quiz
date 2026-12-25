# 🎯 Quiz Project — Django Quiz System

A Django-based quiz platform where creators can build timed quizzes and participants can take them with instant results.

<p align="center">
  <img src="https://img.shields.io/badge/Django-4.x-green?style=for-the-badge&logo=django" />
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap" />
  <img src="https://img.shields.io/badge/SQLite-Database-lightgrey?style=for-the-badge" />
</p>

---

## 📖 Overview

**Quiz Project** is a full-featured Django web application that enables quiz creators to design, publish, and manage quizzes, while quiz takers can attempt them and view instant results with a countdown timer.

> ⚠️ **Note:** I'm not a frontend developer — if you are, contributions to improve the UI are welcome!

## ✨ Features

### For Quiz Creators
- **User authentication** — signup, login, logout
- **Create, edit, and delete quizzes**
- **Add unlimited questions** (4 answer choices per question)
- **Set a timer** for each quiz
- **View results dashboard** with participant scores

### For Quiz Takers
- **Attempt a quiz** (one attempt per user)
- **Countdown timer** displayed during the quiz
- **Instant results** with correct answers highlighted
- **Personal result history**

## 🚀 Installation

```bash
# 1. Clone the repository
git clone https://github.com/alirezz2030/quiz.git
cd quiz

# 2. Create a virtual environment
python -m venv venv

# Activate it:
#   macOS/Linux: source venv/bin/activate
#   Windows:     venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Run the development server
python manage.py runserver

# 6. Open the app
# http://127.0.0.1:8000/
```

## 💻 Usage

1. **Sign up** as a new user
2. **Create a quiz** and add questions with answer choices
3. **Share the quiz link** with participants
4. Quiz takers attempt the quiz once and view results immediately

## 🛠️ Technologies Used

| Layer | Technology |
|-------|------------|
| Backend | Django (Class-Based Views) |
| Frontend | Bootstrap 5, HTML, CSS |
| Database | SQLite (default), PostgreSQL (optional) |
| Auth | Django built-in user model |

## 🤝 Contributing

Feel free to fork the repo, make changes, and submit a pull request. Contributions are welcome — especially frontend/UI improvements!

```bash
git checkout -b feature/your-feature
git commit -m "Add: your feature"
git push origin feature/your-feature
```

## 📄 License

This project is open-source and available for personal and educational use.

---

## 👤 Author

**Alireza (alirezz2030)**  
Python & Django Developer | Data Analysis  
GitHub: [github.com/alirezz2030](https://github.com/alirezz2030)  
LinkedIn: [www.linkedin.com/in/narimannamjo](https://www.www.linkedin.com/in/narimannamjo)

## 🔗 Share

If you found this project useful, feel free to share:

[![Share on LinkedIn](https://img.shields.io/badge/Share%20on-LinkedIn-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/shareArticle?mini=true&url=https://github.com/alirezz2030/quiz&title=Quiz%20Project&summary=A%20Django-based%20quiz%20system%20for%20creating%20and%20taking%20timed%20quizzes.&source=https://github.com/alirezz2030)


# 🔐 CyberTrain CLI

**A Cybersecurity Awareness Training Tool**

---

## 📌 Overview

**CyberTrain CLI** is a lightweight, command-line cybersecurity awareness training application designed to help students and beginners understand essential security concepts through interactive quizzes.

The tool focuses on **learning by practice**, **immediate feedback**, and **mastery-based repetition**, making cybersecurity concepts easy to understand for non-technical users.

---

## 🎯 Purpose

The purpose of CyberTrain CLI is to:

* Simplify common cybersecurity concepts
* Educate students through quiz-based learning
* Reinforce weak areas with explanations and retries
* Provide an offline, easy-to-run training utility

This project is suitable for:

* Students and beginners
* Cybersecurity awareness sessions
* Educational demonstrations
* Self-learning and practice

---

## 🧠 Key Features

* 📚 Topic-based cybersecurity quizzes
* 🔁 Immediate retry until correct answer (mastery-based learning)
* 📖 Explanations for incorrect answers
* 📊 End-of-quiz performance summary
* 🧾 External JSON-based question files (editable at runtime)
* 🖥️ Command-line interface (CLI)
* 🪟 Windows double-click execution using `.bat` file
* ⚙️ Clean and modular backend design

---

## 📂 Project Structure

```
cybertrain/
│
├── cli.py                  # Application entry point
├── run_cybertrain.bat      # Windows double-click launcher
│
├── engine/
│   ├── quiz_engine.py      # Quiz logic, retry handling, summary
│   └── topic_loader.py    # Topic and question loader
│
├── topics/
│   ├── passwords.json
│   ├── phishing.json
│   ├── financial_data.json
│   ├── privacy.json
│   └── malware.json
│
└── README.md
```

---

## 📚 Available Topics

1. Passwords & Authentication
2. Phishing & Social Engineering
3. Financial & Sensitive Data Security
4. Data Privacy & Digital Footprint
5. Malware & Safe Internet Usage

Each topic is stored in a separate JSON file and can be updated without modifying the code.

---

## ▶️ How to Run

### Option 1: Windows (Recommended)

1. Open the project folder
2. Double-click **`run_cybertrain.bat`**
3. The CLI application will start

### Option 2: Command Line

```bash
cd cybertrain
python cli.py
```

Make sure Python 3 is installed on your system.

---

## 🧪 How the Quiz Works

1. User selects a topic
2. Questions are displayed one by one
3. If an answer is incorrect:

   * The correct answer is shown
   * An explanation is provided
   * The same question is asked again
4. The quiz proceeds only after the correct answer
5. A summary is shown at the end

This ensures **concept mastery**, not just quiz completion.

---

## 📝 Adding or Editing Questions

Questions are stored as JSON files inside the `topics/` directory.

### Example format:

```json
{
  "topic": "Example Topic",
  "questions": [
    {
      "question": "Sample question?",
      "options": ["Option A", "Option B"],
      "answer": 1,
      "explanation": "Explanation shown when the answer is incorrect."
    }
  ]
}
```

### Important Notes:

* `answer` is a **0-based index**
* `explanation` is optional but recommended
* Changes apply automatically on the next run

---

## 🛡️ Design Principles

* Beginner-friendly language
* No external dependencies
* Clear separation of logic and data
* Defensive input validation
* Ethical and educational focus

---

## 🚀 Future Enhancements

Possible future improvements include:

* Progress and history tracking
* Difficulty levels (Beginner / Intermediate)
* Multi-language support (English / Roman Urdu)
* Packaging as a Windows executable (`.exe`)

---

## 📄 License

This project is open-source and intended for **educational and awareness purposes only**.

---

## 🤝 Contributions

Contributions are welcome.
You can improve questions, add new topics, or enhance the learning experience.

---

## 📬 Faizan Ali

Developed as a cybersecurity awareness and learning initiative.

---

### ✅ Final Note

CyberTrain CLI is designed to **educate, reinforce, and simplify cybersecurity awareness**, making security knowledge accessible to everyone.

---



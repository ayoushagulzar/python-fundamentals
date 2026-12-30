# 🐍 Python Fundamentals

<p align="center">
  <img src="https://img.shields.io/badge/PURPOSE-LEARNING%20REFERENCE-3DA9FC?style=for-the-badge&labelColor=2B3042" alt="Purpose: Learning Reference">
  <img src="https://img.shields.io/badge/LANGUAGE-PYTHON-7057E8?style=for-the-badge&labelColor=2B3042" alt="Language: Python">
  <img src="https://img.shields.io/badge/FOCUS-CORE%20PYTHON-D63384?style=for-the-badge&labelColor=2B3042" alt="Focus: Core Python">
  <img src="https://img.shields.io/badge/TOOLS-GIT%20%26%20GITHUB-E67E22?style=for-the-badge&labelColor=2B3042" alt="Tools: Git and GitHub">
</p>

---

## 📖 About

This repository contains my Python learning: practice programs, concept examples and small CLI projects, organized into eight phases from basic syntax to modern Python and tooling.

---

## 📂 Repository Structure

```text
python-fundamentals/
├── phase-01-fundamentals/
├── phase-02-collections-and-functions/
├── phase-03-program-structure/
├── phase-04-object-oriented-programming/
├── phase-05-exceptions-and-file-handling/
├── phase-06-real-world-python-concepts/
├── phase-07-modern-python/
├── phase-08-tooling/
├── projects/
├── requirements.txt
└── README.md
```

| Folder | What's inside |
| --- | --- |
| `phase-01` | Variables, input, strings, operators, loops, `math`, `random` |
| `phase-02` | Lists, tuples, sets, dictionaries, functions, comprehensions, `match` |
| `phase-03` | Modules, imports, scope, `if __name__ == "__main__"` |
| `phase-04` | Classes, inheritance, encapsulation, polymorphism, magic methods, decorators |
| `phase-05` | Exceptions, reading and writing TXT, JSON and CSV files |
| `phase-06` | API requests, dates and times, multithreading |
| `phase-07` | Type hints, dataclasses, pathlib, generators, context managers, async |
| `phase-08` | Logging, testing with pytest |

---

## 🎮 Mini Projects

| Project | Description |
| --- | --- |
| [Student Grade Manager](projects/student_grade_manager.py) | Add students and marks, find averages, grades and the topper |
| [Contact Book](projects/contact_book.py) | Add, search, update and delete contacts |
| [Banking Program](projects/banking_program.py) | Deposit, withdraw and check balance |
| [Hangman](projects/hangman-game/hangman.py) | Guess the word one letter at a time |
| [Slot Machine](projects/slot_machine.py) | Place bets and spin to win |
| [Number Guessing Game](projects/num_guessing_game.py) | Guess a number with higher/lower hints |
| [Rock Paper Scissors](projects/rock_paper_scissors.py) | Play against the computer |
| [Dice Roller](projects/dice_roller.py) | Roll dice drawn in ASCII art |
| [Encryption](projects/encryption.py) | Encrypt and decrypt messages with a random key |

---

## ⚙️ Running

Requires **Python 3.12+**.

```bash
python -m pip install -r requirements.txt
cd projects
python dice_roller.py
```

> Run each file from inside its own folder.

To run the tests:

```bash
python -m pip install pytest
cd phase-08-tooling
python -m pytest
```

---

## 🛠️ Tools

- Python 3
- Visual Studio Code
- Git & GitHub

---

## 📝 Notes

- Code is organized by topic, one phase per folder.
- `.gitignore` excludes virtual environments, caches, logs and `.env` files.

---

## 📚 Source

- Bro Code – Python Full Course (phases 1–6)
- Claude – phases 7 and 8

---

> *A record of my Python foundations, from first program to modern Python.*

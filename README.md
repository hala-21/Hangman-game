# Letter Guessing Game (Python)

## Overview

This repository contains a **simple letter-guessing game** implemented in Python. The project was developed **purely for practice** while studying the Udemy course **"Python for Programmers" by IBM Skills Network**.

Course link (official):
[https://www.udemy.com/course/python-for-programmers/](https://www.udemy.com/course/python-for-programmers/)

This is **not a production-ready application**. It is intentionally minimal and focuses on reinforcing core Python concepts.

---

## Learning Objectives

This practice project targets the following fundamentals:

* Variables and data types
* `for` loops and indexing
* Conditional logic (`if / elif`)
* Functions and `global` variables
* Basic user input handling
* Simple game-state control (lives system)

---

## How the Game Works

* A fixed 3-letter word is stored in the program.
* The player guesses each letter **by position**.
* The player starts with **3 lives**.
* Each wrong guess reduces one life.
* The game ends when:

  * All letters are guessed correctly, or
  * Lives reach zero.

**Real-life analogy:**
This mimics basic validation logic used in PIN verification, password checks, or step-by-step form validation.

---

## Requirements

* Python 3.8 or higher
* No external libraries required

Run using:

```bash
python ichibannocodo.py
```

---

## Limitations (Intentional)

* Word is hardcoded
* No input sanitization
* Uses `global` state
* No replay option

These limitations are acceptable **for a learning-focused exercise**.

---

## Possible Improvements (Alternatives)

* Random word selection using `random.choice()`
* Replace `global` variables with a class-based design
* Add input validation (length, characters)
* Convert to a full Hangman-style game
* Add unit tests using `unittest` or `pytest`

---

## Further Practice Tips

* Rewrite the game using **functions only** (no globals)
* Rebuild it using **Object-Oriented Programming**
* Add logging instead of `print()`
* Track score across multiple rounds

---

## Summary

* Purpose: **Learning & practice only**
* Scope: **Introductory Python concepts**
* Context: **Udemy – Python for Programmers (IBM)**
* Outcome: Strengthened understanding of control flow and basic program structure

---

## Reference

* IBM Skills Network – Python for Programmers:
  [https://www.coursera.org/learn/python-for-applied-data-science-ai](https://www.coursera.org/learn/python-for-applied-data-science-ai)

---

**Author:** Practice project by Hala Abdeen

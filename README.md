# Student Grade Manager

A simple command-line (CLI) application built in Python to manage students and their grades, using Object-Oriented Programming (OOP) concepts.

**Internship Task:** Week 2 — Functions, OOP & Modules
**AlgoHub Software House Python Internship**

---

## Project Overview

This project lets you:
- Add students (including a special "Honors" student type)
- Add grades for each student
- View each student's average, letter grade, and pass/fail status
- View the overall class average

It demonstrates:
- Functions & Scope
- Classes & Objects
- `__init__` constructors
- Inheritance & `super()`
- Custom Module System (`import`)
- Encapsulation

---


---

## Dataset Information

This project does not use an external dataset. All data (student names, roll numbers, grades) is entered manually by the user through the CLI at runtime.

---

## Installation Guide

### Requirements
- Python 3.7 or higher
- No external libraries needed

### Steps to Run
1. Download or clone this repository
2. Open a terminal in the project folder
3. Run:

---

## How to Use
- **1** – Add a new student (choose honors or regular)
- **2** – Add a grade to an existing student (search by roll number)
- **3** – View all students with average, letter grade, pass/fail
- **4** – View the class-wide average
- **5** – Exit the program

---

## Concepts Demonstrated

| Task Requirement       | Where It's Implemented                              |
|-------------------------|------------------------------------------------------|
| Functions & Scope       | `add_grade()`, `average()`, `main()`                 |
| Classes & Objects       | `Student` class and objects                          |
| `__init__`              | Constructor in `Student` and `HonorsStudent`         |
| Inheritance             | `HonorsStudent(Student)`                             |
| `super()`               | Used in `HonorsStudent.__init__()` and `average()`   |
| Module System / import  | `main.py` imports from `student.py` and `grade_utils.py` |
| Encapsulation           | Data (`self.grades`) bundled with behavior            |

---

## Results & Screenshots

See the `screenshots/` folder for example runs (menu, adding students, class average).

---

## Author

Submitted as part of AlgoHub Software House Python Internship — Week 2 Task.
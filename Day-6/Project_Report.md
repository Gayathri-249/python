# Project Report

## Project Title

Smart Student Record Manager

---

## Objective

The objective of this project is to develop a menu-driven Python application that manages student records efficiently. This project demonstrates the Python concepts learned during Week 1 of the AI Engineering Roadmap.

---

## Problem Statement

Managing student information manually can be difficult and time-consuming. This project provides a simple solution to store, search, update, delete, and manage student records through a command-line interface.

---

## Technologies Used

- Python 3
- Visual Studio Code (VS Code)

---

## Python Concepts Used

- Variables
- Data Types
- User Input and Output
- Operators
- Conditional Statements (if, elif, else)
- Loops (for, while)
- Lists
- Dictionaries
- Functions
- File Handling

---

## Project Features

- Add Student
- View Student Records
- Search Student by Roll Number
- Update Student Details
- Delete Student Record
- Display Student Statistics
- Sort Students by Roll Number, Name, and CGPA
- Save Records to a Text File
- Load Records from a Text File

---

## Project Workflow

1. Display the main menu.
2. Accept the user's choice.
3. Perform the selected operation.
4. Update the student records.
5. Save or load records from a file when required.
6. Continue until the user chooses to exit.

---

## Data Structure Used

The project stores student records using a **list of dictionaries**.

Example:

```python
student = {
    "Roll No": "101",
    "Name": "Gayathri",
    "Age": 20,
    "Branch": "AIML",
    "CGPA": 9.6
}
```

---

## File Handling

Student records are stored in a file named **students.txt**.

Example:

```
101,Gayathri,20,AIML,9.6
102,Rahul,21,CSE,8.8
```

---

## Learning Outcomes

Through this project, I learned how to:

- Design a menu-driven application.
- Organize code using functions.
- Store and manipulate data using lists and dictionaries.
- Perform CRUD (Create, Read, Update, Delete) operations.
- Read from and write to text files.
- Apply Python fundamentals to solve a real-world problem.

---

## Future Enhancements

- Input validation for user entries.
- Password-protected login system.
- Search by student name.
- Export records to CSV format.
- Graphical User Interface (GUI).
- Database integration using SQLite or MySQL.

---

## Conclusion

The Smart Student Record Manager successfully demonstrates the core Python concepts covered during Week 1. It is a practical, menu-driven application that performs student record management efficiently while reinforcing programming fundamentals such as functions, loops, data structures, and file handling.
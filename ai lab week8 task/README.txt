# Lab 8: Mid-Term Preparation – Integrated Practical

## Project Title
Student Campus Guide

## Description
This project is a simple AI-based Student Campus Guide. It accepts student questions, identifies the required university service using keywords, and finds the shortest route using Breadth First Search (BFS).

## Features
1. Identifies five campus services.
2. Cleans and tokenizes student input.
3. Uses a dictionary for keywords and responses.
4. Represents campus departments using a graph.
5. Finds routes using BFS.
6. Handles unknown questions.

## Campus Services
- Registration
- Library
- Accounts
- IT Support
- Examination

## Technologies Used
- Python 3.12
- Dictionaries
- Lists
- Functions
- Loops and conditions
- Text processing
- Breadth First Search (BFS)

## Project Files
- `lab8.py` – Main Python program.
- `Lab8_Report.docx` – Written report.
- `README.txt` – Project information.

## How to Run
Open the terminal in the project folder and enter:

`py -3.12 lab8.py`

## Test Queries
1. Where can I get help with registration?
2. I need a book from the library.
3. I have an internet problem.
4. Where can I play sports? (Unknown query)

## Expected Result
The program identifies recognized services, displays the department name, finds a route from Helpdesk, and provides guidance. For unknown queries, it displays an error message.

## Conclusion
This project revises the Artificial Intelligence concepts learned in Labs 1–7, including PEAS, text processing, dictionaries, graph representation, keyword matching, and BFS.
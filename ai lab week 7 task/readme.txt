# Lab 7: Campus Helpdesk Assistant

## 1. Project Description
The Campus Helpdesk Assistant is a simple AI-based Python program. It accepts student questions, identifies the required university service using keyword matching, and finds the shortest route using Breadth First Search (BFS).

## 2. Technologies Used
- Python 3.12
- VS Code
- Artificial Intelligence concepts
- Natural Language Processing (NLP)
- Breadth First Search (BFS)

## 3. Project Files
- `ailabweek7.py` - Main Python program.
- `README.txt` - Project description and instructions.

## 4. Campus Support Locations
The program uses the following campus locations:

- Helpdesk
- Registration
- IT Support
- Accounts
- Library
- Examination

## 5. Features
- Accepts student questions.
- Converts text into lowercase.
- Tokenizes the question into words.
- Identifies services using keyword rules.
- Uses BFS to find the shortest route.
- Displays the destination and guidance message.
- Provides a fallback response for unknown questions.

## 6. How to Run the Program

1. Open the project folder in VS Code.
2. Open the VS Code terminal.
3. Run the following command:

   `py -3.12 ailabweek7.py`

4. Enter a student question.
5. View the identified service and route.
6. Type `exit` to close the program.

## 7. Example Test Queries

1. Where can I get help with registration?
2. I need help with my exam result.
3. I have an internet problem.
4. Where can I get help with sports?

The first three queries should identify their relevant services. The fourth query should display the unknown-query fallback message.

## 8. AI Concepts Used

- Intelligent Agent: Campus Helpdesk Assistant.
- PEAS: Performance, Environment, Actuators and Sensors.
- Rule-Based System: Keyword matching using conditions.
- NLP: Text cleaning and tokenization.
- Search Algorithm: Breadth First Search (BFS).
- Graph: Campus support locations and connections.

## 9. Limitations
This is a basic rule-based assistant. It only understands predefined keywords and does not provide official university information. Students should contact the relevant university department for confirmation.

## 10. Conclusion
This project combines concepts from AI Labs 1–6 into one simple application. It demonstrates how an intelligent agent can process student queries, identify services and find routes using BFS.
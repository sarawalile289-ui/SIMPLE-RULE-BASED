# Simple Rule-Based Chatbot Using Python

## Project Description

The Simple Rule-Based Chatbot is a Python-based application that interacts with users through text conversations. It uses predefined rules, keywords, regular expressions, and conditional statements to understand user messages and generate appropriate responses.

The chatbot accepts user input, cleans the text, identifies the user's intent through pattern matching, and provides responses based on predefined rules. It supports greetings, general questions, Python information, jokes, study-related conversations, and goodbye messages.

The chatbot maintains a continuous conversation in the terminal until the user chooses to exit.

## Aim

To develop a simple rule-based chatbot using Python that accepts user input, identifies keywords and user intents, and generates appropriate responses using predefined rules and conditional statements.

## Objectives

- Develop a simple interactive chatbot using Python.
- Accept text input from the user.
- Clean and preprocess user input.
- Identify keywords using pattern matching.
- Detect user intents using predefined patterns.
- Generate responses using if-then conditions.
- Maintain continuous text-based conversations.
- Handle unknown inputs and exit conditions.

## Technologies Used

- **Programming Language:** Python 3
- **IDE:** Visual Studio Code
- **Modules:** re, random
- **Concepts:** Conditional Statements, Functions, Loops, Dictionaries, Regular Expressions, Pattern Matching.

## Features

1. Interactive text-based chatbot.
2. Predefined rules and keyword matching.
3. Automatic text cleaning and lowercase conversion.
4. Intent detection using regular expressions.
5. Multiple predefined responses for different intents.
6. Random response selection.
7. Handles unknown user inputs.
8. Continuous conversation through a terminal.
9. Goodbye message and exit functionality.

## Chatbot Intents

The chatbot supports the following intents:

- Greeting
- How are you
- Name identification
- Help
- Python information
- Thank you
- Goodbye
- Study-related conversation
- Jokes

## Working of the Chatbot

1. The chatbot starts and displays a welcome message.
2. The user enters a message.
3. The input text is converted into lowercase.
4. Unnecessary punctuation and extra spaces are removed.
5. The chatbot matches the cleaned text against predefined keyword patterns.
6. The user's intent is identified.
7. A suitable response is selected from the predefined response dictionary.
8. The response is displayed in the terminal.
9. The conversation continues until the user enters a goodbye command.

## Project Structure

```text
Simple-Rule-Based-Chatbot/
│
├── chatbot.py
│
└── README.md
```

## Installation and Execution

### Step 1: Install Python

Install Python 3 on your computer.

### Step 2: Open the Project

Open the Simple-Rule-Based-Chatbot folder in Visual Studio Code.

### Step 3: Open the Terminal

Select Terminal → New Terminal.

### Step 4: Run the Program

Execute the following command:

```bash
python chatbot.py
```

For Windows, you can also use:

```bash
py chatbot.py
```

No additional third-party libraries are required. The project uses Python's built-in modules.

## Sample Output

```text
===================================
       SIMPLE RULE-BASED CHATBOT
===================================
Chatbot: Hello! Welcome to my chatbot.
Chatbot: You can ask me about Python,
         greetings, studies, or jokes.
Chatbot: Type 'bye' to exit the chat.
-----------------------------------

You: Hello
Chatbot: Hi there! Nice to meet you.

You: How are you?
Chatbot: I'm doing great! Thanks for asking.

You: What is your name?
Chatbot: My name is Python Chatbot.

You: Tell me about Python
Chatbot: Python is a popular programming language.

You: Tell me a joke
Chatbot: Why do programmers prefer dark mode?
Because light attracts bugs!

You: Thank you
Chatbot: You're welcome!

You: Bye
Chatbot: Goodbye! Have a great day!

Chat ended. Thank you for chatting!
```

## Testing

The chatbot was tested with different types of user inputs:

- Greeting messages.
- Questions about the chatbot's name.
- Questions about Python.
- Study-related messages.
- Requests for jokes.
- Thank-you messages.
- Unknown inputs.
- Empty inputs.
- Exit commands.

## Conclusion

The Simple Rule-Based Chatbot successfully demonstrates basic chatbot development using Python. It uses predefined rules, regular expressions, keyword matching, and conditional statements to identify user intents and generate suitable responses.

This project provides practical knowledge of text preprocessing, pattern matching, dictionaries, functions, loops, and basic conversational systems.

The project demonstrates how a simple chatbot can simulate a conversation without using machine learning or external AI services.

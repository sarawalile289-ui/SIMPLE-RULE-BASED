
# ============================================
# PROJECT: SIMPLE RULE-BASED CHATBOT
# LANGUAGE: PYTHON
# TYPE: RULE-BASED CHATBOT
# ============================================

import re
import random


# --------------------------------------------
# STEP 1: CLEAN USER INPUT
# --------------------------------------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# --------------------------------------------
# STEP 2: DEFINE CHATBOT RESPONSES
# --------------------------------------------

responses = {

    "greeting": [
        "Hello! How can I help you?",
        "Hi there! Nice to meet you.",
        "Hey! What would you like to talk about?"
    ],

    "how_are_you": [
        "I'm doing great! Thanks for asking.",
        "I'm fine. How about you?",
        "I'm doing well. How can I help you?"
    ],

    "name": [
        "My name is Python Chatbot.",
        "I'm your Simple Rule-Based Chatbot."
    ],

    "help": [
        "I can answer basic questions about Python, "
        "greetings, and general topics."
    ],

    "python": [
        "Python is a popular programming language.",
        "Python is used in AI, machine learning, "
        "web development, and data science."
    ],

    "thanks": [
        "You're welcome!",
        "Happy to help!",
        "My pleasure!"
    ],

    "goodbye": [
        "Goodbye! Have a great day!",
        "See you again. Take care!",
        "Thank you for chatting with me!"
    ],

    "study": [
        "Keep learning and practicing. "
        "Consistency is the key to success!",
        "Practice regularly and never stop learning."
    ],

    "joke": [
        "Why do programmers prefer dark mode? "
        "Because light attracts bugs!",
        "Why did the computer go to the doctor? "
        "Because it had a virus!"
    ]

}


# --------------------------------------------
# STEP 3: DEFINE KEYWORDS AND INTENT PATTERNS
# --------------------------------------------

patterns = {

    "greeting": [
        r"\b(hello|hi|hey|good morning|good afternoon|good evening)\b"
    ],

    "how_are_you": [
        r"\bhow are you\b",
        r"\bhow are you doing\b"
    ],

    "name": [
        r"\bwhat is your name\b",
        r"\bwho are you\b"
    ],

    "help": [
        r"\bhelp\b",
        r"\bwhat can you do\b"
    ],

    "python": [
        r"\bpython\b",
        r"\bprogramming language\b"
    ],

    "thanks": [
        r"\b(thank you|thanks|thank u)\b"
    ],

    "goodbye": [
        r"\b(bye|goodbye|exit|quit|see you)\b"
    ],

    "study": [
        r"\b(study|learning|exam|education)\b"
    ],

    "joke": [
        r"\b(joke|make me laugh|funny)\b"
    ]

}


# --------------------------------------------
# STEP 4: MATCH USER INPUT WITH INTENTS
# --------------------------------------------

def detect_intent(user_input):

    for intent, regex_list in patterns.items():

        for pattern in regex_list:

            if re.search(pattern, user_input):
                return intent

    return "unknown"


# --------------------------------------------
# STEP 5: GENERATE CHATBOT RESPONSE
# --------------------------------------------

def generate_response(user_input):

    cleaned_input = clean_text(user_input)

    # Handle empty input
    if not cleaned_input:
        return "Please type something so I can respond."

    # Detect the user's intent
    intent = detect_intent(cleaned_input)

    # Return a response based on the detected intent
    if intent in responses:

        return random.choice(responses[intent])

    else:

        return (
            "I'm sorry, I don't understand that. "
            "Please ask me something else."
        )


# --------------------------------------------
# STEP 6: MAIN CHATBOT CONVERSATION
# --------------------------------------------

def chatbot():

    print("\n===================================")
    print("       SIMPLE RULE-BASED CHATBOT")
    print("===================================")

    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: You can ask me about Python,")
    print("         greetings, studies, or jokes.")
    print("Chatbot: Type 'bye' to exit the chat.")

    print("-----------------------------------")

    while True:

        # Accept user input
        user_input = input("\nYou: ")

        # Clean the input
        cleaned_input = clean_text(user_input)

        # Exit condition
        if re.search(
            r"\b(bye|goodbye|exit|quit|see you)\b",
            cleaned_input
        ):
            print("Chatbot:", generate_response(user_input))
            print("\nChat ended. Thank you for chatting!")
            break

        # Generate and display response
        response = generate_response(user_input)

        print("Chatbot:", response)


# --------------------------------------------
# STEP 7: START THE CHATBOT
# --------------------------------------------

if __name__ == "__main__":
    chatbot()

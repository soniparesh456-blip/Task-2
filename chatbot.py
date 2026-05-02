import random
import datetime

def greet():
    print("\n=== Advanced AI Chatbot ===")
    print("Type 'bye' to exit.\n")


# response database
responses = {
    "greeting": ["Hello!", "Hi there!", "Hey! Kaise ho?"],
    "how_are_you": ["Main badhiya hu!", "Sab mast hai 😎", "All good!"],
    "name": ["Mera naam SmartBot hai.", "You can call me SmartBot 🤖"],
    "help": ["Main basic chatbot hu, questions puch sakte ho."],
    "python": ["Python ek easy aur powerful language hai.", "Python AI ke liye best hai."],
    "default": ["Samajh nahi aaya 😅", "Thoda aur clearly bolo", "Repeat karoge?"]
}


def get_response(user_input):
    # greeting
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return random.choice(responses["greeting"])

    elif "how are you" in user_input:
        return random.choice(responses["how_are_you"])

    elif "name" in user_input:
        return random.choice(responses["name"])

    elif "help" in user_input:
        return random.choice(responses["help"])

    elif "python" in user_input:
        return random.choice(responses["python"])

    elif "time" in user_input:
        return "Current time: " + datetime.datetime.now().strftime("%H:%M:%S")

    elif "date" in user_input:
        return "Today's date: " + datetime.datetime.now().strftime("%d-%m-%Y")

    elif "bye" in user_input:
        return "bye"

    else:
        return random.choice(responses["default"])


def chatbot():
    greet()

    while True:
        user = input("You: ").lower().strip()

        if user == "":
            print("Bot: Kuch to likho 😅")
            continue

        response = get_response(user)

        if response == "bye":
            print("Bot: Bye bhai! 👋")
            break

        print("Bot:", response)


# run chatbot
chatbot()
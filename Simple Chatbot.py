# ---------------------------------------------------------------
# Simple Chatbot Program
# Author: Your Name
# Description:
#   A beginner-friendly chatbot that responds to user input
#   using basic keyword matching.
# ---------------------------------------------------------------

def chatbot():
    print("🤖 Hello! I'm ChatBot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ['bye', 'exit', 'quit']:
            print("ChatBot: Goodbye! Have a great day! 👋")
            break

        elif 'hello' in user_input or 'hi' in user_input:
            print("ChatBot: Hi there! How can I help you today?")

        elif 'how are you' in user_input:
            print("ChatBot: I'm just a program, but I'm doing great! Thanks for asking.")

        elif 'your name' in user_input:
            print("ChatBot: I'm a simple Python chatbot created by you!")

        elif 'time' in user_input:
            from datetime import datetime
            now = datetime.now().strftime("%H:%M:%S")
            print(f"ChatBot: The current time is {now}.")

        elif 'date' in user_input:
            from datetime import date
            today = date.today().strftime("%B %d, %Y")
            print(f"ChatBot: Today's date is {today}.")

        elif 'joke' in user_input:
            print("ChatBot: Why did the programmer quit his job? Because he didn’t get arrays! 😂")

        else:
            print("ChatBot: I'm not sure how to respond to that yet. 🤔")

if __name__ == "__main__":
    chatbot()

# Advanced Rule-Based Chatbot (Task 8)

def greet_user():
    print("🤖 Hello! I'm ChatBot. Type 'exit' anytime to quit.")
    name = input("What's your name? ")
    return name.capitalize()

def process_input(user_input):
    user_input = user_input.lower()

    # Exit condition
    if "exit" in user_input or "bye" in user_input:
        return "Goodbye! Have a great day!", True

    # Greetings
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "Hello there! How can I help you today?", False

    # Asking about chatbot
    if "what" in user_input and "chatbot" in user_input:
        return "I am a simple rule-based chatbot built with Python!", False

    # Multiple intents handling
    if "your name" in user_input and "how are you" in user_input:
        return "I’m ChatBot and I’m doing great! Thanks for asking.", False

    # General Q&A
    if "how are you" in user_input:
        return "I'm doing well! How about you?", False
    elif "your name" in user_input:
        return "I’m ChatBot, your Python assistant!", False
    elif "time" in user_input:
        from datetime import datetime
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}", False
    elif "date" in user_input:
        from datetime import datetime
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}", False

    # Fallback
    return "I'm not sure I understand that. Can you rephrase?", False

def chatbot():
    name = greet_user()
    print(f"Nice to meet you, {name}! Let's chat 😊")

    while True:
        user_input = input(f"{name}: ")
        response, should_exit = process_input(user_input)
        print(f"Bot: {response}")
        if should_exit:
            break

# Run chatbot
if __name__ == "__main__":
    chatbot()

"""A friendly, rule-based chatbot that runs in the terminal."""

from datetime import datetime


def reply(message: str) -> str:
    """Return a response for a user's message using simple keyword rules."""
    text = message.lower().strip()
    if not text:
        return "Please type a message so I can help."
    if any(greeting in text for greeting in ("hello", "hi", "hey")):
        return "Hello! How can I help you today?"
    if "how are you" in text:
        return "I'm doing well, thank you for asking!"
    if "your name" in text or "who are you" in text:
        return "I'm a simple rule-based chatbot written in Python."
    if "time" in text:
        return f"The current time is {datetime.now():%I:%M %p}."
    if "help" in text:
        return "Try asking my name, how I am, or for the time. Type 'bye' to exit."
    if any(word in text for word in ("bye", "goodbye", "exit", "quit")):
        return "Goodbye! Have a great day."
    return "I don't quite understand that yet. Type 'help' to see what I can answer."


def main() -> None:
    print("Chatbot: Hello! Type 'help' for ideas, or 'bye' to exit.")
    while True:
        message = input("You: ")
        answer = reply(message)
        print(f"Chatbot: {answer}")
        if any(word in message.lower().split() for word in ("bye", "goodbye", "exit", "quit")):
            break


if __name__ == "__main__":
    main()

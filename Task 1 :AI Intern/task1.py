
def get_response(user_input: str) -> str:
  
    text = user_input.lower().strip()

    if text in ("hi", "hello", "hey", "hola"):
        return "Hello there! How can I help you today?"

    elif "how are you" in text:
        return "I'm just a program, but I'm running smoothly! How about you?"

    elif "your name" in text:
        return "I'm ChatBot 1.0, a simple rule-based assistant."

    elif "weather" in text:
        return "I can't check live weather, but I hope it's nice outside!"

    elif "help" in text:
        return "You can ask me to greet you, ask my name, or just chat. Type 'bye' to exit."

    elif "thank" in text:
        return "You're welcome!"

    elif text in ("bye", "exit", "quit", "goodbye"):
        return "EXIT"

    else:
        return "Sorry, I didn't understand that. Could you rephrase?"


def run_chatbot():
    print("=" * 50)
    print(" Rule-Based Chatbot (type 'bye' to exit ans help to see all commands)")
    print("=" * 50)

    while True:
        user_input = input("You: ")

        # Guard against empty input
        if user_input.strip() == "":
            print("Bot: Please type something.")
            continue

        response = get_response(user_input)

        if response == "EXIT":
            print("Bot: Goodbye! Have a great day.")
            break
        else:
            print(f"Bot: {response}")


if __name__ == "__main__":
    run_chatbot()
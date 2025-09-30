def get_response(user_input):
    greetings = ["hi", "hello", "hey"]
    if user_input.lower() in greetings:
        return "Hello! How can I help you?"
    elif "help" in user_input.lower():
        return "Sure, I'm here to assist you. Please tell me your issue."
    elif "thank" in user_input.lower():
        return "You're welcome!"
    else:
        return "I'm sorry, I didn't understand that. Could you please rephrase?"

# Add more functions or NLP-based logic as needed
def main():
    print("Welcome to the Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        response = get_response(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    main()
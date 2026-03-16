# Rule-Based Chatbot (Terminal Version)

responses = {
    "hi": "Hello!",
    "hello": "Hi there!",
    "hey": "Hey! How can I help you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I am a rule-based chatbot built using Python.",
    "who created you": "I was created by Raji using Python.",
    "what can you do": "I can answer simple questions and greetings.",
    "help": "You can ask me things like 'hi', 'how are you', or 'what is your name'."
}

print("Chatbot: Hello! I am your chatbot.")
print("Chatbot: Type 'bye' to exit.\n")

while True:

    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye! Have a great day!")
        break

    elif user_input in responses:
        print("Chatbot:", responses[user_input])

    else:
        print("Chatbot: Sorry, I don't understand that.")
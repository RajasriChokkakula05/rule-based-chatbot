import tkinter as tk

# Rule-based responses
responses = {
    "hi": "Hello!",
    "hello": "Hi there!",
    "hey": "Hey! How can I help you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I am a rule-based chatbot built using Python.",
    "who created you": "I was created by Raji using Python.",
    "what can you do": "I can answer simple questions and greetings.",
    "help": "Try asking: hi, how are you, what is your name."
}

def send_message():

    user_input = entry.get().lower()

    chat_log.insert(tk.END, "You: " + user_input + "\n")

    if user_input == "bye":
        chat_log.insert(tk.END, "Bot: Goodbye! Have a great day!\n")
        entry.delete(0, tk.END)
        return

    elif user_input in responses:
        chat_log.insert(tk.END, "Bot: " + responses[user_input] + "\n")

    else:
        chat_log.insert(tk.END, "Bot: Sorry, I don't understand that.\n")

    entry.delete(0, tk.END)


# Create window
root = tk.Tk()
root.title("Rule-Based Chatbot")

# Chat display area
chat_log = tk.Text(root, height=20, width=50)
chat_log.pack()

# Input field
entry = tk.Entry(root, width=40)
entry.pack()

# Send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack()

root.mainloop()
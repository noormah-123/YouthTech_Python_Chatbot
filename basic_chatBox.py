def respond_to_user(message):
    message = message.lower().strip().replace("!", "").replace(".", "").replace(",", "")

    if message == "hello":
        return "Hello! How can I assist you today?"
    elif message == "hi":
        return "Hi there! What can I do for you?"
    elif message == "ok":
        return "Okay! Let me know if you need anything else."
    elif message == "how are you":
        return "I'm just a bot, so I don't have feelings or emotions like humans do, but thanks for asking!"
    elif message == "what is your name":
        return "I'm a Python Chatbot created by Noormah Shabbir !"
    elif message == "bye":
        return "Goodbye! Have a great day!"
    elif message == "i need your help" or message == "can you help me" or message == "help":
        return "Of course! I'm here to help. What do you need assistance with?"
    elif message == "thank you":
        return "You're welcome! 😊"
    else:
        return "I'm sorry, I didn't understand that. Can you please rephrase?"

def run_chatbot():
    print("💬 Chatbot: Hello! I’m your friendly chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "bye":
            print("💬 Chatbot: Goodbye! See you soon. Best Wishes!")
            break

        response = respond_to_user(user_input)
        print("💬 Chatbot:", response)

# Run the chatbot
run_chatbot()

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hello", "hi", "hey"]:
        return "👋 Hi! How can I help you?"

    elif user_input in ["how are you", "how are you?"]:
        return "😊 I'm fine, thanks! What about you?"

    elif user_input in ["your name", "what is your name"]:
        return "🤖 I'm a simple chatbot created using Python."

    elif user_input in ["bye", "goodbye"]:
        return "👋 Goodbye! Have a great day!"

    elif user_input in ["thanks", "thank you"]:
        return "😊 You're welcome!"

    else:
        return "❓ Sorry, I don't understand that."

# Main chatbot loop
print("🤖 Chatbot is running... (type 'bye' to exit)\n")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("Bot:", response)

    if user_input.lower() in ["bye", "goodbye"]:
        break
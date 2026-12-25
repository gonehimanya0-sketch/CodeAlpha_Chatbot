def chatbot_response(message):
    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"

    elif message == "how are you":
        return "I'm fine, thanks!"

    elif message == "what is your name":
        return "I am a basic Python chatbot."

    elif message == "what can you do":
        return "I can respond to simple messages."

    elif message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that."


print("===== BASIC CHATBOT =====")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Chatbot:", response)

    if user_input.lower().strip() == "bye":
        break
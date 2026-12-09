def get_bot_reply(user_message):
    message = user_message.lower().strip()
    if message in ["hi", "hello", "hey"]:
        return "Hi!"
    elif message in ["how are you", "how are you?"]:
        return "I'm fine, thanks!"
    elif message in ["what is your name", "who are you"]:
        return "I am your CodeAlpha Python Chatbot."
    elif message in ["bye", "goodbye", "exit"]:
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that. Try saying 'hello', 'how are you', or 'bye'."

print("Chatbot is online! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    reply = get_bot_reply(user_input)
    print("Bot:", reply)
    if user_input.lower().strip() in ["bye", "goodbye", "exit"]:
        break

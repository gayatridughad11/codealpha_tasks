def chatbot_reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "I don't understand yet."


while True:
    user_message = input("You: ").strip().lower()
    reply = chatbot_reply(user_message)
    print("Bot:", reply)

    if user_message == "bye":
        break
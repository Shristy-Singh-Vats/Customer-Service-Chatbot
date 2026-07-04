print("===== Customer Service Chatbot =====")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif "order" in user:
        print("Bot: Your order will be delivered within 3-5 working days.")

    elif "refund" in user:
        print("Bot: Your refund will be processed within 7 working days.")

    elif "price" in user:
        print("Bot: Please tell me the product name.")

    elif "contact" in user:
        print("Bot: You can contact us at support@example.com")

    elif "thanks" in user or "thank you" in user:
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Thank you for visiting. Have a nice day!")
        break

    else:
        print("Bot: Sorry, I didn't understand your question.")
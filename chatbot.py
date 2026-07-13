print("=" * 45)
print("        BASIC PYTHON CHATBOT")
print("=" * 45)
print("Welcome! I am your chatbot.")
print("Type 'help' to see available questions.")
print("Type 'bye' to exit.")
print()
while True:
    user = input("You : ").strip().lower()
    if user == "hello":
        print("Bot : Hello! Nice to meet you.")
    elif user == "hi":
        print("Bot : Hi! How can I help you?")
    elif user == "how are you":
        print("Bot : I am fine. Thank you!")
    elif user == "what is your name":
        print("Bot : My name is Python Chatbot.")
    elif user == "what is python":
        print("Bot : Python is a simple and powerful programming language.")
    elif user == "what is ai":
        print("Bot : AI stands for Artificial Intelligence.")
    elif user == "what is github":
        print("Bot : GitHub is a platform to store and share code.")
    elif user == "what is html":
        print("Bot : HTML is used to create web pages.")
    elif user == "what is css":
        print("Bot : CSS is used to design web pages.")
    elif user == "help":
        print("Bot : Try asking:")
        print("- hello")
        print("- how are you")
        print("- what is your name")
        print("- what is python")
        print("- what is ai")
        print("- what is github")
        print("- what is html")
        print("- what is css")
        print("- bye")
    elif user == "thanks" or user == "thank you":
        print("Bot : You're welcome!")
    elif user == "bye":
        print("Bot : Goodbye! Have a great day.")
        break
    else:
        print("Bot : Sorry! I don't understand your question.")
print()
print("=" * 45)
print("      CHATBOT SESSION ENDED")
print("=" * 45)
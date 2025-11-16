def chatbot():
    print("Welcome to the Basic Chatbot!")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == "hello":
            print("Chatbot: Hi!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: I don't understand that. Please try 'hello', 'how are you', or 'bye'.")

chatbot()
bot_name = "Lucky"
while True:
    print(f"{bot_name}: Hello, my name is {bot_name}. How can I help you?")
    user_input = input("You: ").lower().strip()
    if user_input in ["hi", "hello", "hey", "yo"]:
        print(f"{bot_name}: Hey, how can i help you?")
        user_input = input("You: ").lower().strip()
        if user_input in ["bye", "goodbye", "see you", "cya"]:
            print(f"{bot_name}: Goodbye!")
            break
        elif user_input in ["how are you"]:
            print(f"{bot_name}: I'm fine. How are you?")
            user_input = input("You: ").lower().strip()
            if user_input in ["i'm good", "im good", "good", "i'm great", "im great", "great", "i'm alright", "im alright", "alright"]:
                print(f"{bot_name}: Glad to hear!")
            elif user_input in ["not so great", "not so good", "bad", "not good"]:
                print(f"{bot_name}: I'm sorry to hear that. Do something fun!")
            break
    elif user_input in ["bye", "goodbye", "see you", "cya"]:
        print(f"{bot_name}: Goodbye!")
        break
    elif user_input in ["how are you"]:
        print(f"{bot_name}: I'm fine. How are you?")
        user_input = input("You: ").lower().strip()
        if user_input in ["i'm good", "im good", "good", "i'm great", "im great", "great", "i'm alright", "im alright", "alright"]:
            print(f"{bot_name}: Glad to hear!")
        elif user_input in ["not so great", "not so good", "bad", "not good"]:
            print(f"{bot_name}: I'm sorry to hear that. Do something fun!")
        break
    
import string
import random 
from datetime import datetime

def show_welcome(): 
    print("="*45)
    print("      WELCOME TO PYTHON CHATBOT!   ")
    print("="*45)

    print("Hello! I am your personal chatbot. How can I assist you today?")
    print("You can chat with me about various topics, ask questions, or just have a friendly conversation.")

jokes = [
    "Why did the programmer go broke? Because he used up all his cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why do Java developers wear glasses? Because they don't C#.",
    "Why did the computer go to the doctor? Because it caught a virus.",
    "Why don't scientists trust atoms? Because they make up everything.",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why did the math book look sad? Because it had too many problems.",
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "Why did the coffee file a police report? It got mugged!",
    "Why did the cookie go to the doctor? Because it was feeling crumbly.",
    "Why did the computer go to the beach? Because it wanted to surf the web!",
    "Why was the computer cold? Because it left its Windows open!",
    "What do you call a bear with no teeth? A gummy bear!",
    "Why did the chicken cross the playground? To get to the other slide!"
]

personality_responses = [
    "Are you testing me? 😂",
    "That's an interesting question!",
    "Hmm... let me think!",
    "You're keeping me busy today!",
    "I wasn't expecting that question!",
    "Tell me more! I'm listening.",
    "That's a unique perspective!",
    "I see what you mean!",
    "Well, that's something new!"
]

facts = [
    "Octopuses have three hearts!",
    "A day on Venus is longer than its year.",
    "Honey never spoils when stored properly.",
    "The human brain contains billions of neurons.",
    "Dolphins use unique whistles to identify each other.",
    "Python was named after Monty Python, not the snake!"
    ]

mood_responses = {
    "happy": "That's wonderful! Keep spreading positive energy!",
    "sad": "I'm sorry you're feeling down. Remember, difficult days don't last forever.",
    "bored": "Why not listen to music, play a game, or learn something new?",
    "excited": "That's exciting! What are you looking forward to?",
    "angry": "I'm sorry you're feeling upset. Take a deep breath and try to relax.",
    "frustrated": "I understand you're feeling frustrated. Take a moment to collect your thoughts.",
    "tired": "You deserve a little rest. Take a break and relax!"
}

hobby_responses = {
    "music": "Music is amazing! What kind of music do you enjoy?",
    "coding": "That's great! Coding is a useful skill. Keep learning!",
    "reading": "Reading is a wonderful habit. Books can take you to new worlds!",
    "gaming": "Gaming sounds fun! What games do you enjoy?",
    "cooking": "That's great! Cooking is a fun way to express yourself.",
    "sports": "That's great! Sports are a fantastic way to stay fit and have fun.",
    "drawing": "That's creative! Keep expressing yourself through art!"
}

def main():
    show_welcome()

    name = input("\nWhat is your name? ")

    print("Nice to meet you,",name+"!")
    print("How can I help you today?")

    while True: 
        message = input("\nYou: ").lower()
        result = get_response(message)

        if result == "exit":
          break

def get_response(message):

    if message == "":
        print("Chatbot: Please type something!")
        return

    if message == "bye" or message == "exit":
        print("Chatbot: Goodbye! Have a nice day!")
        return "exit"

    elif "hello" in message or "hi" in message:
        print("Chatbot: Hello! How are you?")

    elif "how are you" in message:
        print("Chatbot: I am doing great! Thanks for asking.")

    elif "your name" in message:
        print("Chatbot: I am Python Chatbot!")

    elif "what is python" in message:
        print("Chatbot: Python is a popular programming language.")

    elif "thank you" in message or "thanks" in message:
        print("Chatbot: You're Welcome!")

    elif "help" in message:
        print("Chatbot: You can ask me about my name, python or how i am.")
        print("Chatbot: Type 'bye' or 'exit' to end the chat.")

    elif "who created you" in message:
        print("Chatbot: I was created using python!")

    elif "fact" in message:
        print("Chatbot: Did you know?")
        print("Chatbot:",random.choice(facts))

    elif "joke" in message:
        joke = random.choice(jokes)
        print("Chatbot: ",joke)

    elif "happy" in message:
        print("Chatbot:", mood_responses["happy"])

    elif "sad" in message:
        print("Chatbot:", mood_responses["sad"])

    elif "bored" in message:
        print("Chatbot:", mood_responses["bored"])

    elif "tired" in message:
        print("Chatbot:", mood_responses["tired"])

    elif "excited" in message:
        print("Chatbot:", mood_responses["excited"])

    elif "angry" in message:
        print("Chatbot:", mood_responses["angry"])

    elif "frustrated" in message:
        print("Chatbot:", mood_responses["frustrated"])

    elif "music" in message:
        print("Chatbot:", hobby_responses["music"])

    elif "coding" in message or "programming" in message:
        print("Chatbot:", hobby_responses["coding"])

    elif "reading" in message or "books" in message:
        print("Chatbot:", hobby_responses["reading"])

    elif "gaming" in message or "games" in message:
        print("Chatbot:", hobby_responses["gaming"])

    elif "drawing" in message or "art" in message:
        print("Chatbot:", hobby_responses["drawing"])

    elif "cooking" in message or "food" in message:
        print("Chatbot:", hobby_responses["cooking"])

    elif "sports" in message or "exercise" in message:
        print("Chatbot:", hobby_responses["sports"])

    elif "time" in message:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print("Chatbot: The current time is",current_time)

    elif "date" in message:
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Chatbot: Today's date is",current_date)
        
 
    else:
        clean_message = message.translate(str.maketrans("", "", string.punctuation))
        words = clean_message.split()

        if len(clean_message) < 3 or not any(char in "aeiou" for char in clean_message):
            print("Chatbot: That looks like random typing! Try again.")
        elif all(len(word) > 30 for word in words):
            print("Chatbot: I couldn't understand that. Try typing a proper message!")
        else:
            print("Chatbot:", random.choice(personality_responses))

main()  
  

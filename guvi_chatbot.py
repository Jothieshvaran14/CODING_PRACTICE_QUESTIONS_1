import nltk
import string
from nltk.corpus import stopwords

nltk.download('stopwords', quiet=True)

stop_words = set(stopwords.words('english'))

intents = {
    "greeting": ["hi", "hello", "hey"],
    "goodbye": ["bye", "exit", "quit"],
    "thanks": ["thanks", "thank you"],
    "name": ["what is your name", "who are you"],
    "help": ["help", "what can you do"]
}

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

def get_response(user_input):
    cleaned = clean_text(user_input)

    for intent, patterns in intents.items():
        for pattern in patterns:
            if pattern in cleaned:
                if intent == "greeting":
                    return "Hello! How can I help you?"
                if intent == "goodbye":
                    return "Goodbye! Have a great day."
                if intent == "thanks":
                    return "You're welcome!"
                if intent == "name":
                    return "I am a simple Python chatbot built for GUVI."
                if intent == "help":
                    return "I can greet you, answer basic questions, and exit."

    return "Sorry, I didn't understand that."

def main():
    print("GUVI Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye!")
            break
        response = get_response(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    main()

# chatbot_nlp.py
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import random

# -----------------------
# 1. Training Data
# -----------------------
TRAINING_SAMPLES = [
    # Greetings
    ("hi", "greeting"),
    ("hello", "greeting"),
    ("hey", "greeting"),
    ("good morning", "greeting"),
    ("good evening", "greeting"),
    ("how are you", "greeting"),

    # Asking name
    ("what's your name", "ask_name"),
    ("tell me your name", "ask_name"),
    ("who are you", "ask_name"),
    ("may I know your name", "ask_name"),
    ("your name please", "ask_name"),

    # Goodbye
    ("bye", "goodbye"),
    ("goodbye", "goodbye"),
    ("see you later", "goodbye"),
    ("take care", "goodbye"),
    ("see you soon", "goodbye"),

    # Thanks
    ("thanks", "thanks"),
    ("thank you", "thanks"),
    ("much appreciated", "thanks"),
    ("thanks a lot", "thanks"),

    # Weather
    ("what's the weather", "weather"),
    ("how's the weather", "weather"),
    ("is it raining", "weather"),
    ("is it sunny", "weather")
]

# -----------------------
# 2. Build Intent Classifier
# -----------------------
X_texts, y_labels = zip(*TRAINING_SAMPLES)

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X_texts)

classifier = LogisticRegression()
classifier.fit(X, y_labels)

# -----------------------
# 3. Bot Responses
# -----------------------
RESPONSES = {
    "greeting": ["Hello! How can I help you?", "Hi there! What can I do for you?", "Hey! Need any help?"],
    "ask_name": ["I am your AI assistant.", "You can call me Chatbot.", "I’m ChatGPT’s little cousin."],
    "goodbye": ["Goodbye! Have a nice day.", "See you later!", "Bye! Take care."],
    "thanks": ["You're welcome!", "Glad I could help!", "No problem!"],
    "weather": ["It's always sunny in the virtual world!", "I'm not sure, but I hope it's nice!", "Looks like a perfect day to code!"],
    "unknown": ["Sorry, I didn't understand that.", "Could you please rephrase?", "Hmm... I’m not sure about that."]
}

# -----------------------
# 4. Chat Function
# -----------------------
def get_intent(user_input):
    X_test = vectorizer.transform([user_input])
    intent = classifier.predict(X_test)[0]
    return intent

def chatbot():
    print("🤖 AI Chatbot is ready! Type 'quit' to exit.")
    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "quit":
            print("Bot: Goodbye!")
            break
        intent = get_intent(user_input)
        response = random.choice(RESPONSES.get(intent, RESPONSES["unknown"]))
        print(f"Bot: {response}")

# -----------------------
# 5. Run Chatbot
# -----------------------
if __name__ == "__main__":
    chatbot()

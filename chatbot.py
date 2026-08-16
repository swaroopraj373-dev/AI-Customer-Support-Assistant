import json
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def preprocess_text(text):
    text = text.lower()
    words = word_tokenize(text)
    stop_words = set(stopwords.words("english"))
    filtered_words = [
        word for word in words
        if word.isalnum() and word not in stop_words
    ]
    return filtered_words

def load_faq_data():
    with open("data/faq.json", "r", encoding="utf-8") as file:
        return json.load(file)

def find_best_match(user_text, faq_data):
    user_words = preprocess_text(user_text)
    best_match = None
    best_score = 0
    for faq in faq_data:
        score = 0
        for keyword in faq["keywords"]:
            keyword_words = preprocess_text(keyword)
            if all(word in user_words for word in keyword_words):
                score += len(keyword_words)
        if score > best_score:
            best_score = score
            best_match = faq
    return best_match

contextual_responses = {
    "how are you": "I'm doing great! Thank you for asking. How can I help you today?",
    "how r u": "I'm doing great! Thank you for asking. How can I help you today?",
    "how r you": "I'm doing great! Thank you for asking. How can I help you today?",
    "how are u": "I'm doing great! Thank you for asking. How can I help you today?",
    "how r u doing": "I'm doing great! Thank you for asking. How can I help you today?",
    "good morning": "Good morning! 👋 How can I assist you today?",
    "good afternoon": "Good afternoon! 👋 How can I assist you today?",
    "good evening": "Good evening! 👋 How can I assist you today?",
    "bye": "Goodbye! 👋 Thank you for contacting customer support.",
    "goodbye": "Goodbye! 👋 Have a great day!"
}
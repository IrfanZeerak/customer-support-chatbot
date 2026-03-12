import json
import random
from .nlp import preprocess

# Load intents
with open("data/intents.json") as file:
    intents = json.load(file)

def match_intent(user_input):
    tokens = preprocess(user_input)
    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            pattern_tokens = preprocess(pattern)
            if any(word in tokens for word in pattern_tokens):
                return intent
    return None

def get_response(user_input):
    intent = match_intent(user_input)
    if intent:
        return random.choice(intent["responses"])
    return "Sorry, I didn't understand that. Can you rephrase?"
import string

def clean_text(text):
    text = text.lower()
    text = text.strip()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def tokenize(text):
    return text.split()

def preprocess(text):
    text = clean_text(text)
    tokens = tokenize(text)
    return tokens
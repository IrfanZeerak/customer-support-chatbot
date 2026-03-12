from .responses import get_response

class Chatbot:

    def __init__(self, name="SupportBot"):
        self.name = name

    def reply(self, message):
        return get_response(message)
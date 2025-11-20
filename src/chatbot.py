import json
import random
from src.nlp_utils import text_similarity

class ChatBot:
    def __init__(self, intents_file="data/intents.json"):
        with open(intents_file, "r", encoding="utf-8") as f:
            self.data = json.load(f)["intents"]

    def get_response(self, user_input):
        best_tag = None
        best_score = 0.0

        for intent in self.data:
            patterns = intent["patterns"]
            scores = text_similarity(user_input, patterns)
            max_score = max(scores) if len(scores) else 0.0

            if max_score > best_score:
                best_score = max_score
                best_tag = intent["tag"]

        # threshold sederhana
        if best_score < 0.2:
            return "Maaf, saya kurang paham. Bisa ulangi dengan kata lain?"

        for intent in self.data:
            if intent["tag"] == best_tag:
                return random.choice(intent["responses"])

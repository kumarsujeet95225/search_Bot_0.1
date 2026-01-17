# learning_handler.py

import os
import json
from collections import defaultdict

class AdaptiveLearningEngine:
    def __init__(self, model_path='learning_memory.json'):
        self.model_path = model_path
        self.memory = defaultdict(list)
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            with open(self.model_path, 'r') as f:
                try:
                    self.memory = json.load(f)
                except json.JSONDecodeError:
                    self.memory = defaultdict(list)
        else:
            self.memory = defaultdict(list)

    def save_model(self):
        with open(self.model_path, 'w') as f:
            json.dump(self.memory, f, indent=2)

    def update(self, query, intent):
        """Learn from new query and intent pair"""
        if intent and query:
            self.memory[intent].append(query)

    def get_examples(self, intent):
        """Return learned examples for a given intent"""
        return self.memory.get(intent, [])


# conversation_memory.py

class ContextAwareMemory:
    def __init__(self, max_history=50):
        self.history = []
        self.max_history = max_history

    def add(self, user_input):
        """Add a user query to the conversation history."""
        self.history.append(user_input)
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def get_context(self, window=5):
        """Get the last few conversation inputs as context."""
        return self.history[-window:]





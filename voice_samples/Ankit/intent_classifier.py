# intent_classifier.py
import joblib

class HybridIntentClassifier:
    def __init__(self, model_path="enhanced_intent_model.pkl"):
        self.model = joblib.load(model_path)
    
    def classify(self, text, context=None):
        return self.model.predict([text])[0]

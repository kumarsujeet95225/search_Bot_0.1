# intent_classifier.py
import spacy
import joblib
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
import numpy as np
from fuzzywuzzy import fuzz
import os

class HybridIntentClassifier:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_md")
        self.ml_model = self._load_ml_model()
        self.rules = self._init_rules()
        
    def _load_ml_model(self):
        model_path = "intent_model.pkl"
        if os.path.exists(model_path):
            return joblib.load(model_path)
        return None
    
    def _init_rules(self):
        # Rule-based patterns for common intents
        return {
            "greeting": ["hello", "hi", "namaste", "hey"],
            "get_time": ["time", "what time", "current time", "समय"],
            "get_weather": ["weather", "मौसम", "temperature", "hot", "cold"],
            "search_web": ["search", "google", "find", "look up", "खोज"],
            "send_message": ["message", "text", "whatsapp", "send", "भेजो"],
            "open_app": ["open", "start", "launch", "खोलो"],
            "exit": ["exit", "bye", "stop", "close", "बंद"]
        }
    
    def classify(self, text, context=None):
        """Hybrid intent classification"""
        # First try rule-based matching
        rule_based = self._rule_based_classification(text)
        if rule_based != "unknown":
            return rule_based
            
        # Fallback to ML model if available
        if self.ml_model:
            try:
                return self._ml_classification(text)
            except:
                return self._fallback_classification(text)
        else:
            return self._fallback_classification(text)
    
    def _rule_based_classification(self, text):
        """Rule-based intent matching"""
        text = text.lower()
        for intent, patterns in self.rules.items():
            for pattern in patterns:
                if fuzz.partial_ratio(pattern, text) > 80:
                    return intent
        return "unknown"
    
    def _ml_classification(self, text):
        """Machine learning based classification"""
        # Convert text to feature vector
        vec = self._text_to_vector(text).reshape(1, -1)
        return self.ml_model.predict(vec)[0]
    
    def _fallback_classification(self, text):
        """Fallback when no model available"""
        doc = self.nlp(text)
        
        # Check for important verbs
        verbs = [token.lemma_ for token in doc if token.pos_ == "VERB"]
        if "send" in verbs or "message" in verbs:
            return "send_message"
        elif "open" in verbs or "start" in verbs:
            return "open_app"
        elif "search" in verbs or "find" in verbs:
            return "search_web"
        elif "time" in text or "समय" in text:
            return "get_time"
        elif "weather" in text or "मौसम" in text:
            return "get_weather"
        else:
            return "unknown"
    
    def _text_to_vector(self, text):
        """Convert text to feature vector"""
        doc = self.nlp(text)
        return doc.vector
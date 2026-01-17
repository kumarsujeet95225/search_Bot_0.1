# emotion_detector.py
import numpy as np
from textblob import TextBlob
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
import joblib
import os

class MultiModalEmotionDetector:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_md")
        self.voice_model = self._init_voice_model()
        self.text_model = self._init_text_model()
        self.emotions = ["happy", "sad", "angry", "neutral", "surprise", "fear"]
        
    def _init_voice_model(self):
        # Placeholder for voice emotion model
        # In real implementation, load a pre-trained model
        return None
        
    def _init_text_model(self):
        model_path = "text_emotion_model.pkl"
        if os.path.exists(model_path):
            return joblib.load(model_path)
        else:
            # Fallback to simple text analysis
            return None
    
    def detect_from_text(self, text):
        """Detect emotion from text input"""
        if self.text_model:
            try:
                # Use ML model if available
                vec = self._text_to_vector(text)
                emotion_idx = self.text_model.predict([vec])[0]
                return self.emotions[emotion_idx]
            except:
                # Fallback to TextBlob
                return self._basic_text_analysis(text)
        else:
            return self._basic_text_analysis(text)
    
    def detect_from_speech(self, audio_features=None):
        """Detect emotion from voice (placeholder implementation)"""
        # In real implementation, analyze audio features
        return "neutral"  # Default
    
    def _text_to_vector(self, text):
        """Convert text to feature vector"""
        doc = self.nlp(text)
        return doc.vector
    
    def _basic_text_analysis(self, text):
        """Fallback text emotion analysis"""
        analysis = TextBlob(text)
        
        # Hindi emotion keywords
        hindi_emotions = {
            "happy": ["खुश", "अच्छा", "मस्त", "बढ़िया"],
            "sad": ["दुख", "उदास", "निराश", "दुखी"],
            "angry": ["गुस्सा", "क्रोध", "नाराज", "चिढ़"]
        }
        
        # Check Hindi words first
        for emotion, words in hindi_emotions.items():
            if any(word in text for word in words):
                return emotion
        
        # English sentiment analysis
        polarity = analysis.sentiment.polarity
        if polarity > 0.3:
            return "happy"
        elif polarity < -0.3:
            return "sad"
        elif "!" in text and polarity > 0:
            return "surprise"
        elif "angry" in text or "mad" in text:
            return "angry"
        else:
            return "neutral"
    
    def current_emotion(self):
        """Get cached emotion state"""
        return self._current_emotion if hasattr(self, '_current_emotion') else "neutral"
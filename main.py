import os
import json
import psutil
import time
import subprocess
import datetime
import webbrowser
import requests
import random
import pyttsx3
import pyautogui
import pywhatkit
import speech_recognition as sr
import spacy
import joblib
import numpy as np
import threading
import hashlib
import socket
import wolframalpha
import openai
import pickle
import soundfile as sf
import librosa
import warnings
import logging
from fuzzywuzzy import process
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import LabelEncoder
from pygame import mixer
from cryptography.fernet import Fernet
from bs4 import BeautifulSoup
from newsapi import NewsApiClient
from pyowm import OWM
from pyowm.utils.config import get_default_config
from functools import lru_cache
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
import cv2
from screeninfo import get_monitors
import pyperclip
import platform
import GPUtil
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import google.generativeai as genai

# Suppress warnings
warnings.filterwarnings('ignore')

# === LOGGING CONFIGURATION ===
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('assistant.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# === ENUMS ===
class EmotionState(Enum):
    HAPPY = "happy"
    NEUTRAL = "neutral"
    SAD = "sad"
    ANGRY = "angry"
    EXCITED = "excited"
    CALM = "calm"

class IntentType(Enum):
    GREETING = "greeting"
    QUERY = "query"
    COMMAND = "command"
    CONTROL = "control"
    CREATIVE = "creative"
    SYSTEM = "system"

# === DATACLASSES ===
@dataclass
class UserProfile:
    name: str
    voice_id: str
    preferences: Dict[str, Any]
    history: List[str]
    emotion_history: List[EmotionState]
    last_active: datetime.datetime

@dataclass
class CommandResult:
    success: bool
    message: str
    data: Any = None
    emotion: EmotionState = EmotionState.NEUTRAL

# === ADVANCED CONFIGURATION ===
class AdvancedConfig:
    # User Configuration
    USERNAME = "Ankit"
    ASSISTANT_NAME = "Aura"
    CITY = "Raxaul"
    LANGUAGE = "en-IN"
    TIMEZONE = "Asia/Kolkata"
    
    # API Keys (Replace with your actual keys)
    WEATHER_API_KEY = "6992ca0deb1ed89054356e7dafb05f6b"
    WOLFRAM_ALPHA_KEY = "6GJRW3-82HWA8YPLPKEY"
    OPENAI_KEY = "YOUR_OPENAI_KEY"
    NEWS_API_KEY = "YOUR_NEWS_API_KEY"
    GEMINI_KEY = "YOUR_GEMINI_KEY"
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_FILE = os.path.join(BASE_DIR, "intent_model.pkl")
    MEMORY_FILE = os.path.join(BASE_DIR, "secure_memory.enc")
    INDEX_FILE = os.path.join(BASE_DIR, "file_index.json")
    VOICE_PROFILES_DIR = os.path.join(BASE_DIR, "voice_profiles")
    VOICE_SAMPLES_DIR = os.path.join(BASE_DIR, "voice_samples")
    LEARNING_DATA_FILE = os.path.join(BASE_DIR, "learning_data.json")
    
    # System Parameters
    MAX_HISTORY = 100
    MAX_CONTEXT = 10
    MAX_THREADS = 4
    RESPONSE_TIMEOUT = 30
    VOICE_CONFIDENCE_THRESHOLD = 0.75
    
    # Contacts Database
    CONTACTS = {
        "maa": "+919431278255",
        "sujeet": "+916207547235",
        "papa": "+919430923916",
        "indrajeet": "+919771135178"
    }
    
    # Application Paths
    APP_PATHS = {
        "vs code": r"C:\Users\ankit\AppData\Local\Programs\Microsoft VS Code\Code.exe",
        "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
        "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": r"C:\Windows\System32\notepad.exe",
        "calculator": r"C:\Windows\System32\calc.exe"
    }
    
    # Browser Configuration
    BROWSERS = {
        "brave": r"C:\Users\ankit\Desktop\Brave.lnk",
        "edge": r"C:\Users\ankit\Desktop\Edge.lnk",
        "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe"
    }
    
    # System Commands
    SYSTEM_COMMANDS = {
        "shutdown": "shutdown /s /t 1",
        "restart": "shutdown /r /t 1",
        "sleep": "rundll32.exe powrprof.dll,SetSuspendState 0,1,0",
        "lock": "rundll32.exe user32.dll,LockWorkStation",
        "hibernate": "shutdown /h"
    }
    
    # Email Configuration
    EMAIL_CONFIG = {
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "sender_email": "your_email@gmail.com",
        "sender_password": "your_password"
    }

# === ENCRYPTION MANAGER ===
class EncryptionManager:
    def __init__(self):
        self.key_file = os.path.join(AdvancedConfig.BASE_DIR, "memory_key.key")
        self.cipher = self._load_or_create_key()
    
    def _load_or_create_key(self):
        """Load existing key or create new one"""
        if os.path.exists(self.key_file):
            with open(self.key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
        return Fernet(key)
    
    def encrypt_data(self, data: Dict) -> bytes:
        """Encrypt dictionary data"""
        json_str = json.dumps(data, ensure_ascii=False)
        return self.cipher.encrypt(json_str.encode())
    
    def decrypt_data(self, encrypted_data: bytes) -> Dict:
        """Decrypt to dictionary"""
        decrypted = self.cipher.decrypt(encrypted_data)
        return json.loads(decrypted.decode())

# === ADVANCED SPEECH PROCESSOR ===
class AdvancedSpeechProcessor:
    def __init__(self):
        self.engine = self._init_tts_engine()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.audio_queue = Queue()
        self.is_listening = False
        self._adjust_for_ambient_noise()
    
    def _init_tts_engine(self) -> pyttsx3.Engine:
        """Initialize advanced TTS engine"""
        try:
            engine = pyttsx3.init()
            voices = engine.getProperty('voices')
            
            # Configure voice properties
            engine.setProperty('rate', 185)  # Slightly faster for natural speech
            engine.setProperty('volume', 0.95)
            engine.setProperty('pitch', 110)  # Higher pitch for friendliness
            
            # Select best available voice
            preferred_voices = ['zira', 'david', 'hazel', 'eva']
            for voice in voices:
                for preferred in preferred_voices:
                    if preferred in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        logger.info(f"Selected voice: {voice.name}")
                        return engine
            
            # Fallback to first available voice
            if voices:
                engine.setProperty('voice', voices[0].id)
            
            return engine
        except Exception as e:
            logger.error(f"TTS Engine initialization failed: {e}")
            raise
    
    def _adjust_for_ambient_noise(self):
        """Adjust recognizer for ambient noise"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            self.recognizer.dynamic_energy_threshold = True
            self.recognizer.energy_threshold = 4000
    
    def speak(self, text: str, emotion: EmotionState = EmotionState.NEUTRAL, 
              speed: float = 1.0) -> CommandResult:
        """Advanced speech synthesis with emotion modulation"""
        try:
            # Emotion-based voice modulation
            if emotion == EmotionState.HAPPY:
                self.engine.setProperty('rate', 200 * speed)
                self.engine.setProperty('volume', 1.0)
            elif emotion == EmotionState.SAD:
                self.engine.setProperty('rate', 140 * speed)
                self.engine.setProperty('volume', 0.8)
            elif emotion == EmotionState.ANGRY:
                self.engine.setProperty('rate', 220 * speed)
                self.engine.setProperty('pitch', 120)
            elif emotion == EmotionState.EXCITED:
                self.engine.setProperty('rate', 210 * speed)
                self.engine.setProperty('pitch', 115)
            
            # Add emotion prefix
            emotion_prefix = {
                EmotionState.HAPPY: "😊 ",
                EmotionState.SAD: "😔 ",
                EmotionState.ANGRY: "😠 ",
                EmotionState.EXCITED: "🎉 ",
                EmotionState.CALM: "😌 "
            }
            
            display_text = f"{emotion_prefix.get(emotion, '🤖 ')}{text}"
            print(f"\n{'='*60}\n{display_text}\n{'='*60}")
            
            # Speak the text
            self.engine.say(text)
            self.engine.runAndWait()
            
            # Reset to defaults
            self.engine.setProperty('rate', 185)
            self.engine.setProperty('volume', 0.95)
            self.engine.setProperty('pitch', 110)
            
            return CommandResult(True, "Speech successful", emotion=emotion)
        except Exception as e:
            logger.error(f"Speech synthesis error: {e}")
            return CommandResult(False, f"Speech error: {str(e)}")
    
    def listen(self, timeout: int = 5, phrase_time_limit: int = 10) -> Tuple[str, float]:
        """Advanced speech recognition with confidence scoring"""
        try:
            with self.microphone as source:
                logger.info("🎤 Listening...")
                print("\n" + "🎤" * 20 + " LISTENING " + "🎤" * 20)
                
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
            
            # Try multiple recognition services
            try:
                # Primary: Google Speech Recognition
                text = self.recognizer.recognize_google(
                    audio, 
                    language=AdvancedConfig.LANGUAGE,
                    show_all=False
                )
                confidence = 0.85
                
                # Save audio for training
                self._save_audio_sample(audio)
                
                logger.info(f"Recognized: {text} (confidence: {confidence})")
                return text.lower(), confidence
                
            except sr.UnknownValueError:
                return "", 0.0
            except sr.RequestError as e:
                logger.error(f"API unavailable: {e}")
                return "", 0.0
                
        except Exception as e:
            logger.error(f"Listening error: {e}")
            return "", 0.0
    
    def _save_audio_sample(self, audio):
        """Save audio data for training"""
        try:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(
                AdvancedConfig.VOICE_SAMPLES_DIR, 
                f"sample_{timestamp}.wav"
            )
            
            # Create directory if it doesn't exist
            os.makedirs(AdvancedConfig.VOICE_SAMPLES_DIR, exist_ok=True)
            
            # Save audio data
            with open(filename, 'wb') as f:
                f.write(audio.get_wav_data())
                
        except Exception as e:
            logger.warning(f"Could not save audio sample: {e}")
    
    def continuous_listen(self, callback):
        """Start continuous listening in background"""
        self.is_listening = True
        
        def listen_loop():
            while self.is_listening:
                try:
                    text, confidence = self.listen(timeout=1, phrase_time_limit=5)
                    if text and confidence > 0.7:
                        callback(text, confidence)
                except Exception as e:
                    logger.error(f"Continuous listen error: {e}")
                time.sleep(0.1)
        
        thread = threading.Thread(target=listen_loop, daemon=True)
        thread.start()
        return thread

# === INTELLIGENT MEMORY MANAGER ===
class IntelligentMemoryManager:
    def __init__(self):
        self.encryption = EncryptionManager()
        self.memory_file = AdvancedConfig.MEMORY_FILE
        self.data = self._load_memory()
        self.conversation_history = []
        self.short_term_memory = []
        self.long_term_memory = []
        self.user_profiles = {}
        self._load_user_profiles()
    
    def _load_memory(self) -> Dict:
        """Load encrypted memory"""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'rb') as f:
                    encrypted = f.read()
                return self.encryption.decrypt_data(encrypted)
        except Exception as e:
            logger.error(f"Memory load error: {e}")
        return {
            "conversations": [],
            "preferences": {},
            "learned_patterns": {},
            "user_data": {},
            "system_state": {}
        }
    
    def _load_user_profiles(self):
        """Load user voice profiles"""
        try:
            profiles_file = os.path.join(AdvancedConfig.VOICE_PROFILES_DIR, "profiles.enc")
            if os.path.exists(profiles_file):
                with open(profiles_file, 'rb') as f:
                    encrypted = f.read()
                profiles_data = self.encryption.decrypt_data(encrypted)
                self.user_profiles = profiles_data
        except Exception as e:
            logger.warning(f"Could not load user profiles: {e}")
    
    def save(self):
        """Save memory to encrypted file"""
        try:
            # Update with current data
            self.data["conversations"] = self.conversation_history[-100:]
            self.data["short_term"] = self.short_term_memory
            self.data["long_term"] = self.long_term_memory
            
            encrypted = self.encryption.encrypt_data(self.data)
            with open(self.memory_file, 'wb') as f:
                f.write(encrypted)
            
            # Save user profiles
            self._save_user_profiles()
            
            logger.info("Memory saved successfully")
        except Exception as e:
            logger.error(f"Memory save error: {e}")
    
    def _save_user_profiles(self):
        """Save user profiles"""
        try:
            os.makedirs(AdvancedConfig.VOICE_PROFILES_DIR, exist_ok=True)
            profiles_file = os.path.join(AdvancedConfig.VOICE_PROFILES_DIR, "profiles.enc")
            encrypted = self.encryption.encrypt_data(self.user_profiles)
            with open(profiles_file, 'wb') as f:
                f.write(encrypted)
        except Exception as e:
            logger.error(f"User profiles save error: {e}")
    
    def add_conversation(self, user_input: str, assistant_response: str, 
                        emotion: EmotionState, intent: IntentType):
        """Add conversation to memory"""
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user": user_input,
            "assistant": assistant_response,
            "emotion": emotion.value,
            "intent": intent.value,
            "context": self.get_context(3)
        }
        self.conversation_history.append(entry)
        
        # Keep history within limits
        if len(self.conversation_history) > AdvancedConfig.MAX_HISTORY:
            self.conversation_history = self.conversation_history[-AdvancedConfig.MAX_HISTORY:]
    
    def get_context(self, n: int = 5) -> List[str]:
        """Get conversation context"""
        return [entry["user"] for entry in self.conversation_history[-n:]]
    
    def learn_pattern(self, pattern: str, response: str):
        """Learn new response pattern"""
        if "learned_patterns" not in self.data:
            self.data["learned_patterns"] = {}
        self.data["learned_patterns"][pattern] = response
    
    def get_pattern_response(self, pattern: str) -> Optional[str]:
        """Get learned response for pattern"""
        return self.data.get("learned_patterns", {}).get(pattern)
    
    def update_user_preference(self, key: str, value: Any):
        """Update user preferences"""
        if "preferences" not in self.data:
            self.data["preferences"] = {}
        self.data["preferences"][key] = value
    
    def get_user_preference(self, key: str, default: Any = None) -> Any:
        """Get user preference"""
        return self.data.get("preferences", {}).get(key, default)

# === HYBRID INTENT CLASSIFIER ===
class HybridIntentClassifier:
    def __init__(self):
        self.model_path = AdvancedConfig.MODEL_FILE
        self.vectorizer_path = os.path.join(AdvancedConfig.BASE_DIR, "vectorizer.pkl")
        self.encoder_path = os.path.join(AdvancedConfig.BASE_DIR, "label_encoder.pkl")
        self.intents_path = os.path.join(AdvancedConfig.BASE_DIR, "intents.json")
        
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        self.intents_data = {}
        self.nlp = None
        
        self._initialize()
    
    def _initialize(self):
        """Initialize classifier components"""
        try:
            # Load spaCy model
            try:
                self.nlp = spacy.load("en_core_web_md")
            except:
                logger.warning("spaCy model not found, using basic NLP")
            
            # Load intents from JSON
            if os.path.exists(self.intents_path):
                with open(self.intents_path, 'r', encoding='utf-8') as f:
                    self.intents_data = json.load(f)
            
            # Load trained model if exists
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                self.vectorizer = joblib.load(self.vectorizer_path)
                self.label_encoder = joblib.load(self.encoder_path)
                logger.info("Intent classifier model loaded successfully")
            else:
                logger.warning("No trained model found. Using rule-based classification")
                
        except Exception as e:
            logger.error(f"Intent classifier initialization error: {e}")
    
    def classify(self, text: str, context: List[str] = None) -> Tuple[str, float]:
        """Classify intent with confidence"""
        try:
            # Try ML model first
            if self.model and self.vectorizer:
                features = self.vectorizer.transform([text])
                probabilities = self.model.predict_proba(features)[0]
                max_prob_idx = np.argmax(probabilities)
                confidence = probabilities[max_prob_idx]
                
                if confidence > 0.7:
                    intent = self.label_encoder.inverse_transform([max_prob_idx])[0]
                    return intent, float(confidence)
            
            # Fallback to rule-based classification
            return self._rule_based_classification(text, context), 0.6
            
        except Exception as e:
            logger.error(f"Classification error: {e}")
            return "unknown", 0.0
    
    def _rule_based_classification(self, text: str, context: List[str]) -> str:
        """Rule-based intent classification"""
        text_lower = text.lower()
        
        # Greetings
        greetings = ["hello", "hi", "hey", "namaste", "good morning", "good afternoon", "good evening"]
        if any(greet in text_lower for greet in greetings):
            return "greeting"
        
        # Time queries
        time_keywords = ["time", "clock", "ka time", "samay"]
        if any(keyword in text_lower for keyword in time_keywords):
            return "get_time"
        
        # Weather queries
        weather_keywords = ["weather", "mausam", "temperature", "barish", "rain"]
        if any(keyword in text_lower for keyword in weather_keywords):
            return "get_weather"
        
        # Search queries
        search_keywords = ["search", "google", "find", "look up", "batao", "kya hai"]
        if any(keyword in text_lower for keyword in search_keywords):
            return "search_web"
        
        # System commands
        system_keywords = ["open", "start", "launch", "run", "close", "shutdown", "restart"]
        if any(keyword in text_lower for keyword in system_keywords):
            return "system_command"
        
        # Media control
        media_keywords = ["play", "pause", "stop", "volume", "music", "song", "video"]
        if any(keyword in text_lower for keyword in media_keywords):
            return "media_control"
        
        # Calculation
        calc_keywords = ["calculate", "math", "add", "subtract", "multiply", "divide"]
        if any(keyword in text_lower for keyword in calc_keywords):
            return "calculate"
        
        # News
        news_keywords = ["news", "headlines", "khabar", "samachar"]
        if any(keyword in text_lower for keyword in news_keywords):
            return "get_news"
        
        # Message
        message_keywords = ["message", "whatsapp", "sms", "text", "send"]
        if any(keyword in text_lower for keyword in message_keywords):
            return "send_message"
        
        # Email
        email_keywords = ["email", "mail", "gmail", "outlook"]
        if any(keyword in text_lower for keyword in email_keywords):
            return "send_email"
        
        # Reminder
        reminder_keywords = ["remind", "reminder", "alarm", "yaad dilao"]
        if any(keyword in text_lower for keyword in reminder_keywords):
            return "set_reminder"
        
        # Question/Answer
        question_words = ["what", "when", "where", "why", "how", "who", "which", "can you", "could you"]
        if any(text_lower.startswith(word) for word in question_words):
            return "question_answer"
        
        # Creative tasks
        creative_keywords = ["write", "create", "generate", "compose", "make", "build"]
        if any(keyword in text_lower for keyword in creative_keywords):
            return "creative_task"
        
        # Fallback to general conversation
        return "conversation"

# === MULTIMODAL EMOTION DETECTOR ===
class MultimodalEmotionDetector:
    def __init__(self):
        self.model_path = os.path.join(AdvancedConfig.BASE_DIR, "emotion_model.pkl")
        self.emotion_history = []
        self.current_emotion = EmotionState.NEUTRAL
        
    def detect_from_text(self, text: str) -> EmotionState:
        """Detect emotion from text content"""
        try:
            # Analyze text sentiment
            text_lower = text.lower()
            
            # Positive indicators
            positive_words = ["happy", "good", "great", "awesome", "wonderful", 
                            "excellent", "thanks", "thank you", "love", "like"]
            
            # Negative indicators
            negative_words = ["sad", "bad", "angry", "hate", "dislike", 
                            "terrible", "awful", "upset", "frustrated"]
            
            # Excited indicators
            excited_words = ["wow", "amazing", "fantastic", "excited", "yay", 
                           "hurray", "awesome", "incredible"]
            
            # Calculate scores
            positive_score = sum(1 for word in positive_words if word in text_lower)
            negative_score = sum(1 for word in negative_words if word in text_lower)
            excited_score = sum(1 for word in excited_words if word in text_lower)
            
            # Determine emotion
            if excited_score > 2:
                emotion = EmotionState.EXCITED
            elif positive_score > negative_score:
                emotion = EmotionState.HAPPY
            elif negative_score > positive_score:
                if "angry" in text_lower or "frustrated" in text_lower:
                    emotion = EmotionState.ANGRY
                else:
                    emotion = EmotionState.SAD
            else:
                # Check for questions (indicates curiosity/neutral)
                if text_lower.endswith('?'):
                    emotion = EmotionState.NEUTRAL
                else:
                    emotion = EmotionState.CALM
            
            self.current_emotion = emotion
            self.emotion_history.append(emotion)
            
            # Keep history manageable
            if len(self.emotion_history) > 20:
                self.emotion_history = self.emotion_history[-20:]
            
            return emotion
            
        except Exception as e:
            logger.error(f"Emotion detection error: {e}")
            return EmotionState.NEUTRAL
    
    def detect_from_speech(self, audio_features: Dict) -> EmotionState:
        """Detect emotion from speech features (pitch, speed, volume)"""
        # This would integrate with voice_model.pkl
        # For now, return current emotion
        return self.current_emotion
    
    def get_emotional_response(self, base_response: str, emotion: EmotionState) -> str:
        """Add emotional flavor to responses"""
        emotional_prefixes = {
            EmotionState.HAPPY: ["Great! ", "Awesome! ", "Perfect! "],
            EmotionState.SAD: ["I understand. ", "I'm here for you. "],
            EmotionState.ANGRY: ["Let's resolve this. ", "I understand your frustration. "],
            EmotionState.EXCITED: ["Wow! ", "That's exciting! ", "Fantastic! "],
            EmotionState.CALM: ["Alright. ", "Certainly. ", "Understood. "]
        }
        
        prefixes = emotional_prefixes.get(emotion, [""])
        prefix = random.choice(prefixes)
        
        return f"{prefix}{base_response}"

# === ADVANCED FEATURE MANAGER ===
class AdvancedFeatureManager:
    def __init__(self, speech_processor: AdvancedSpeechProcessor, 
                 memory_manager: IntelligentMemoryManager):
        self.speech = speech_processor
        self.memory = memory_manager
        self.executor = ThreadPoolExecutor(max_workers=AdvancedConfig.MAX_THREADS)
        
        # Initialize APIs
        self.weather_api = self._init_weather_api()
        self.news_api = self._init_news_api()
        
        # System state
        self.system_state = {
            "volume": 50,
            "brightness": 80,
            "wifi": True,
            "bluetooth": False
        }
    
    def _init_weather_api(self):
        """Initialize weather API"""
        try:
            config_dict = get_default_config()
            config_dict['language'] = 'en'
            return OWM(AdvancedConfig.WEATHER_API_KEY, config_dict)
        except Exception as e:
            logger.error(f"Weather API init error: {e}")
            return None
    
    def _init_news_api(self):
        """Initialize news API"""
        try:
            return NewsApiClient(api_key=AdvancedConfig.NEWS_API_KEY)
        except Exception as e:
            logger.error(f"News API init error: {e}")
            return None
    
    def execute_command(self, intent: str, query: str, emotion: EmotionState) -> CommandResult:
        """Execute command based on intent"""
        try:
            # Map intent to function
            intent_handlers = {
                "greeting": self.handle_greeting,
                "get_time": self.handle_time,
                "get_weather": self.handle_weather,
                "search_web": self.handle_search,
                "system_command": self.handle_system_command,
                "media_control": self.handle_media_control,
                "calculate": self.handle_calculation,
                "get_news": self.handle_news,
                "send_message": self.handle_message,
                "send_email": self.handle_email,
                "set_reminder": self.handle_reminder,
                "question_answer": self.handle_question,
                "creative_task": self.handle_creative,
                "conversation": self.handle_conversation
            }
            
            handler = intent_handlers.get(intent, self.handle_unknown)
            return handler(query, emotion)
            
        except Exception as e:
            logger.error(f"Command execution error: {e}")
            return CommandResult(False, f"Error: {str(e)}", emotion=EmotionState.SAD)
    
    def handle_greeting(self, query: str, emotion: EmotionState) -> CommandResult:
        """Handle greetings"""
        greetings = [
            f"Hello {AdvancedConfig.USERNAME}! How can I assist you today?",
            f"Hi there! Ready to help you with anything.",
            f"Namaste! I'm listening to your commands.",
            f"Hey {AdvancedConfig.USERNAME}! What can I do for you?"
        ]
        
        response = random.choice(greetings)
        return CommandResult(True, response, emotion=EmotionState.HAPPY)
    
    def handle_time(self, query: str, emotion: EmotionState) -> CommandResult:
        """Get current time with details"""
        now = datetime.datetime.now()
        
        if "detailed" in query or "complete" in query:
            time_str = now.strftime("%I:%M:%S %p")
            date_str = now.strftime("%A, %B %d, %Y")
            day_of_year = now.timetuple().tm_yday
            week_number = now.isocalendar()[1]
            
            response = (f"The time is {time_str}. Today is {date_str}. "
                       f"It's day {day_of_year} of the year, week {week_number}.")
        else:
            time_str = now.strftime("%I:%M %p")
            response = f"The time is {time_str}"
        
        return CommandResult(True, response, emotion=emotion)
    
    def handle_weather(self, query: str, emotion: EmotionState) -> CommandResult:
        """Get weather information"""
        try:
            if not self.weather_api:
                raise Exception("Weather API not initialized")
            
            mgr = self.weather_api.weather_manager()
            observation = mgr.weather_at_place(AdvancedConfig.CITY)
            weather = observation.weather
            
            # Current weather
            temp = weather.temperature('celsius')
            status = weather.detailed_status
            humidity = weather.humidity
            wind = weather.wind()
            
            response = (f"Current weather in {AdvancedConfig.CITY}: "
                       f"Temperature: {temp['temp']}°C (feels like {temp['feels_like']}°C), "
                       f"Condition: {status.capitalize()}, "
                       f"Humidity: {humidity}%, "
                       f"Wind: {wind['speed']} m/s")
            
            # Add forecast if requested
            if "forecast" in query or "tomorrow" in query:
                forecast_mgr = mgr.forecast_at_place(AdvancedConfig.CITY, '3h')
                tomorrow = forecast_mgr.forecast.weathers[8]  # Approximately tomorrow
                response += f". Tomorrow: {tomorrow.detailed_status}, {tomorrow.temperature('celsius')['temp']}°C"
            
            return CommandResult(True, response, emotion=emotion)
            
        except Exception as e:
            error_msg = f"Could not fetch weather data: {str(e)}"
            return CommandResult(False, error_msg, emotion=EmotionState.SAD)
    
    def handle_search(self, query: str, emotion: EmotionState) -> CommandResult:
        """Search the web"""
        # Extract search query
        search_terms = ["search", "google", "find", "look up"]
        for term in search_terms:
            if term in query.lower():
                search_query = query.lower().split(term)[-1].strip()
                break
        else:
            search_query = query
        
        if not search_query:
            # Ask for search term
            response = "What would you like me to search for?"
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
        
        # Determine search engine
        if "youtube" in query.lower():
            url = f"https://www.youtube.com/results?search_query={search_query}"
            engine = "YouTube"
        elif "bing" in query.lower():
            url = f"https://www.bing.com/search?q={search_query}"
            engine = "Bing"
        else:
            url = f"https://www.google.com/search?q={search_query}"
            engine = "Google"
        
        # Open in browser
        webbrowser.open(url)
        
        response = f"Searching {engine} for: {search_query}"
        return CommandResult(True, response, emotion=EmotionState.HAPPY)
    
    def handle_system_command(self, query: str, emotion: EmotionState) -> CommandResult:
        """Execute system commands"""
        query_lower = query.lower()
        
        # Open applications
        for app_name, app_path in AdvancedConfig.APP_PATHS.items():
            if app_name in query_lower:
                try:
                    os.startfile(app_path)
                    response = f"Opening {app_name}"
                    return CommandResult(True, response, emotion=EmotionState.HAPPY)
                except Exception as e:
                    return CommandResult(False, f"Could not open {app_name}: {str(e)}", 
                                       emotion=EmotionState.SAD)
        
        # System control commands
        if "shutdown" in query_lower:
            response = "Shutting down the system in 1 minute. Say cancel to abort."
            # Schedule shutdown
            subprocess.run(["shutdown", "/s", "/t", "60"])
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
        
        elif "restart" in query_lower:
            response = "Restarting the system in 1 minute. Say cancel to abort."
            subprocess.run(["shutdown", "/r", "/t", "60"])
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
        
        elif "cancel" in query_lower and ("shutdown" in query_lower or "restart" in query_lower):
            subprocess.run(["shutdown", "/a"])
            response = "Shutdown/Restart cancelled."
            return CommandResult(True, response, emotion=EmotionState.HAPPY)
        
        elif "lock" in query_lower:
            os.system("rundll32.exe user32.dll,LockWorkStation")
            response = "System locked."
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
        
        elif "screenshot" in query_lower:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            pyautogui.screenshot().save(filename)
            response = f"Screenshot saved as {filename}"
            return CommandResult(True, response, emotion=EmotionState.HAPPY)
        
        elif "volume" in query_lower:
            if "up" in query_lower or "increase" in query_lower:
                self.system_state["volume"] = min(100, self.system_state["volume"] + 10)
            elif "down" in query_lower or "decrease" in query_lower:
                self.system_state["volume"] = max(0, self.system_state["volume"] - 10)
            elif "mute" in query_lower:
                self.system_state["volume"] = 0
            
            response = f"Volume set to {self.system_state['volume']}%"
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
        
        return CommandResult(False, "Unknown system command", emotion=EmotionState.SAD)
    
    def handle_media_control(self, query: str, emotion: EmotionState) -> CommandResult:
        """Control media playback"""
        query_lower = query.lower()
        
        if "play" in query_lower:
            # Extract song/movie name
            media_query = query_lower.replace("play", "").strip()
            if media_query:
                # Search on YouTube
                url = f"https://www.youtube.com/results?search_query={media_query}"
                webbrowser.open(url)
                response = f"Playing {media_query} on YouTube"
            else:
                # Play/pause toggle
                pyautogui.press("playpause")
                response = "Toggled play/pause"
        
        elif "pause" in query_lower:
            pyautogui.press("playpause")
            response = "Media paused"
        
        elif "stop" in query_lower:
            pyautogui.press("stop")
            response = "Media stopped"
        
        elif "next" in query_lower:
            pyautogui.press("nexttrack")
            response = "Next track"
        
        elif "previous" in query_lower or "back" in query_lower:
            pyautogui.press("prevtrack")
            response = "Previous track"
        
        elif "volume" in query_lower:
            if "up" in query_lower:
                pyautogui.press("volumeup")
                response = "Volume increased"
            elif "down" in query_lower:
                pyautogui.press("volumedown")
                response = "Volume decreased"
            elif "mute" in query_lower:
                pyautogui.press("volumemute")
                response = "Volume muted"
        
        else:
            response = "Media command executed"
        
        return CommandResult(True, response, emotion=emotion)
    
    def handle_calculation(self, query: str, emotion: EmotionState) -> CommandResult:
        """Perform calculations"""
        try:
            # Extract mathematical expression
            calc_query = query.lower().replace("calculate", "").replace("what is", "").strip()
            
            # Simple evaluation for safety
            allowed_chars = "0123456789+-*/.()% "
            if all(c in allowed_chars for c in calc_query):
                result = eval(calc_query)
                response = f"The result is {result}"
            else:
                # Use Wolfram Alpha for complex calculations
                client = wolframalpha.Client(AdvancedConfig.WOLFRAM_ALPHA_KEY)
                res = client.query(query)
                result = next(res.results).text
                response = f"According to Wolfram Alpha: {result}"
            
            return CommandResult(True, response, emotion=EmotionState.HAPPY)
            
        except Exception as e:
            error_msg = f"Calculation error: {str(e)}"
            return CommandResult(False, error_msg, emotion=EmotionState.SAD)
    
    def handle_news(self, query: str, emotion: EmotionState) -> CommandResult:
        """Fetch news headlines"""
        try:
            if not self.news_api:
                raise Exception("News API not initialized")
            
            # Determine category
            categories = ['business', 'entertainment', 'general', 
                         'health', 'science', 'sports', 'technology']
            category = "general"
            for cat in categories:
                if cat in query.lower():
                    category = cat
                    break
            
            # Fetch news
            top_headlines = self.news_api.get_top_headlines(
                category=category,
                language='en',
                country='in',
                page_size=5
            )
            
            articles = top_headlines['articles']
            if not articles:
                response = f"No news found in {category} category."
                return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
            
            # Format response
            response = f"Top {category} news headlines:\n"
            for i, article in enumerate(articles[:3], 1):
                title = article['title'].split(' - ')[0]
                response += f"{i}. {title}\n"
            
            return CommandResult(True, response, emotion=emotion)
            
        except Exception as e:
            error_msg = f"Could not fetch news: {str(e)}"
            return CommandResult(False, error_msg, emotion=EmotionState.SAD)
    
    def handle_message(self, query: str, emotion: EmotionState) -> CommandResult:
        """Send WhatsApp message"""
        try:
            # Extract contact name
            for contact in AdvancedConfig.CONTACTS:
                if contact in query.lower():
                    contact_name = contact
                    break
            else:
                # Ask for contact
                response = "Who would you like to message?"
                return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
            
            # Extract message
            message = query.lower().replace("message", "").replace(contact_name, "").strip()
            if not message:
                # Ask for message
                response = f"What message should I send to {contact_name}?"
                return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
            
            # Send message
            phone_number = AdvancedConfig.CONTACTS[contact_name]
            pywhatkit.sendwhatmsg_instantly(
                phone_no=phone_number,
                message=message,
                wait_time=15,
                tab_close=True
            )
            
            response = f"Message sent to {contact_name}"
            return CommandResult(True, response, emotion=EmotionState.HAPPY)
            
        except Exception as e:
            error_msg = f"Message sending failed: {str(e)}"
            return CommandResult(False, error_msg, emotion=EmotionState.SAD)
    
    def handle_email(self, query: str, emotion: EmotionState) -> CommandResult:
        """Send email"""
        response = "Email feature will be implemented in next version."
        return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
    
    def handle_reminder(self, query: str, emotion: EmotionState) -> CommandResult:
        """Set reminder"""
        response = "Reminder feature will be implemented in next version."
        return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
    
    def handle_question(self, query: str, emotion: EmotionState) -> CommandResult:
        """Answer questions using AI"""
        try:
            # Try Wolfram Alpha first for factual questions
            client = wolframalpha.Client(AdvancedConfig.WOLFRAM_ALPHA_KEY)
            res = client.query(query)
            answer = next(res.results).text if res.results else None
            
            if answer and len(answer) < 500:  # Reasonable length
                response = answer
            else:
                # Fallback to general response
                responses = [
                    f"That's an interesting question about {query.split()[0]}.",
                    f"I'm learning about {query.split()[0]} myself!",
                    "Let me think about that...",
                    "Great question! I'll need to research that more."
                ]
                response = random.choice(responses)
            
            return CommandResult(True, response, emotion=EmotionState.HAPPY)
            
        except Exception as e:
            logger.error(f"Question answering error: {e}")
            response = "I need to learn more to answer that question properly."
            return CommandResult(True, response, emotion=EmotionState.NEUTRAL)
    
    def handle_creative(self, query: str, emotion: EmotionState) -> CommandResult:
        """Handle creative tasks"""
        creative_responses = [
            "I'd love to help with that creative task!",
            "Let me put on my creative hat...",
            "Time to get creative!",
            "I'm ready to create something amazing!"
        ]
        
        response = random.choice(creative_responses)
        return CommandResult(True, response, emotion=EmotionState.EXCITED)
    
    def handle_conversation(self, query: str, emotion: EmotionState) -> CommandResult:
        """Handle general conversation"""
        # Check for learned responses
        learned_response = self.memory.get_pattern_response(query)
        if learned_response:
            return CommandResult(True, learned_response, emotion=emotion)
        
        # Default conversation responses
        conversation_responses = [
            "That's interesting! Tell me more.",
            "I understand. What else would you like to talk about?",
            "I'm listening. Please continue.",
            "Fascinating! I'd love to hear more about that."
        ]
        
        response = random.choice(conversation_responses)
        return CommandResult(True, response, emotion=emotion)
    
    def handle_unknown(self, query: str, emotion: EmotionState) -> CommandResult:
        """Handle unknown commands"""
        unknown_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "That's beyond my current capabilities, but I'm learning!",
            "I need more training to handle that request.",
            "Let me think about how to help with that..."
        ]
        
        response = random.choice(unknown_responses)
        return CommandResult(False, response, emotion=EmotionState.NEUTRAL)

# === MAIN ASSISTANT CLASS ===
class UltimateVoiceAssistant:
    def __init__(self):
        logger.info("Initializing Ultimate Voice Assistant v3.0")
        
        # Initialize core components
        self.speech_processor = AdvancedSpeechProcessor()
        self.memory_manager = IntelligentMemoryManager()
        self.emotion_detector = MultimodalEmotionDetector()
        self.intent_classifier = HybridIntentClassifier()
        self.feature_manager = AdvancedFeatureManager(
            self.speech_processor, 
            self.memory_manager
        )
        
        # System state
        self.is_running = False
        self.current_user = None
        self.session_start_time = None
        
        # Initialize APIs
        self._initialize_apis()
        
        # Welcome message
        self._welcome()
    
    def _initialize_apis(self):
        """Initialize external APIs"""
        try:
            # OpenAI
            if AdvancedConfig.OPENAI_KEY and AdvancedConfig.OPENAI_KEY != "YOUR_OPENAI_KEY":
                openai.api_key = AdvancedConfig.OPENAI_KEY
            
            # Gemini AI
            if AdvancedConfig.GEMINI_KEY and AdvancedConfig.GEMINI_KEY != "YOUR_GEMINI_KEY":
                genai.configure(api_key=AdvancedConfig.GEMINI_KEY)
            
            logger.info("APIs initialized successfully")
        except Exception as e:
            logger.error(f"API initialization error: {e}")
    
    def _welcome(self):
        """Display welcome message"""
        welcome_text = f"""
        {'═'*60}
        🚀 ULTIMATE VOICE ASSISTANT v3.0
        {'─'*60}
        🤖 Assistant: {AdvancedConfig.ASSISTANT_NAME}
        👤 User: {AdvancedConfig.USERNAME}
        📍 Location: {AdvancedConfig.CITY}
        🕐 Timezone: {AdvancedConfig.TIMEZONE}
        💾 Memory: {len(self.memory_manager.conversation_history)} entries
        {'═'*60}
        """
        print(welcome_text)
        
        # Speak welcome
        self.speech_processor.speak(
            f"Hello {AdvancedConfig.USERNAME}! I am {AdvancedConfig.ASSISTANT_NAME}, "
            f"your advanced voice assistant. Ready to serve!",
            EmotionState.HAPPY
        )
    
    def authenticate_user(self) -> bool:
        """Authenticate user via voice"""
        try:
            self.speech_processor.speak(
                "Voice authentication required. Please say your name.",
                EmotionState.NEUTRAL
            )
            
            name, confidence = self.speech_processor.listen()
            
            if name and confidence > AdvancedConfig.VOICE_CONFIDENCE_THRESHOLD:
                # Simple name matching
                if AdvancedConfig.USERNAME.lower() in name.lower():
                    self.current_user = AdvancedConfig.USERNAME
                    self.speech_processor.speak(
                        f"Authentication successful. Welcome back, {self.current_user}!",
                        EmotionState.HAPPY
                    )
                    return True
            
            self.speech_processor.speak(
                "Authentication failed. Access denied.",
                EmotionState.ANGRY
            )
            return False
            
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return False
    
    def process_query(self, query: str) -> CommandResult:
        """Process user query through pipeline"""
        try:
            # Detect emotion
            emotion = self.emotion_detector.detect_from_text(query)
            
            # Classify intent
            intent, confidence = self.intent_classifier.classify(query)
            
            logger.info(f"Query: {query}")
            logger.info(f"Intent: {intent} (confidence: {confidence:.2f})")
            logger.info(f"Emotion: {emotion.value}")
            
            # Execute command
            result = self.feature_manager.execute_command(intent, query, emotion)
            
            # Add emotional flavor to response
            emotional_response = self.emotion_detector.get_emotional_response(
                result.message, 
                emotion
            )
            
            # Update memory
            self.memory_manager.add_conversation(
                query, 
                emotional_response, 
                emotion, 
                IntentType(intent)
            )
            
            # Learn from interaction
            if result.success:
                self.memory_manager.learn_pattern(query, emotional_response)
            
            return CommandResult(
                result.success,
                emotional_response,
                result.data,
                emotion
            )
            
        except Exception as e:
            logger.error(f"Query processing error: {e}")
            error_msg = "I encountered an error processing your request. Please try again."
            return CommandResult(False, error_msg, emotion=EmotionState.SAD)
    
    def run_interactive(self):
        """Run interactive session"""
        self.is_running = True
        self.session_start_time = datetime.datetime.now()
        
        logger.info("Starting interactive session")
        
        # Main loop
        while self.is_running:
            try:
                # Listen for input
                query, confidence = self.speech_processor.listen()
                
                if not query:
                    continue
                
                # Check for exit commands
                exit_commands = ["exit", "stop", "bye", "goodbye", "quit", 
                               "band karo", "chhodo", "jaane do"]
                if any(cmd in query.lower() for cmd in exit_commands):
                    self.shutdown()
                    break
                
                # Process query
                result = self.process_query(query)
                
                # Speak response
                if result.message:
                    self.speech_processor.speak(result.message, result.emotion)
                
                # Brief pause
                time.sleep(0.5)
                
            except KeyboardInterrupt:
                self.shutdown()
                break
            except Exception as e:
                logger.error(f"Session error: {e}")
                self.speech_processor.speak(
                    "I encountered an error. Let's continue.",
                    EmotionState.SAD
                )
    
    def shutdown(self):
        """Graceful shutdown"""
        logger.info("Initiating shutdown sequence")
        
        # Calculate session duration
        if self.session_start_time:
            duration = datetime.datetime.now() - self.session_start_time
            duration_str = str(duration).split('.')[0]
            logger.info(f"Session duration: {duration_str}")
        
        # Save memory
        self.memory_manager.save()
        
        # Farewell message
        farewells = [
            "Goodbye! Have a great day!",
            "See you next time!",
            "Signing off. Take care!",
            "Shutting down. Stay awesome!"
        ]
        
        farewell = random.choice(farewells)
        self.speech_processor.speak(farewell, EmotionState.HAPPY)
        
        self.is_running = False
        logger.info("Assistant shutdown complete")
    
    def quick_command(self, command: str):
        """Execute quick command without full session"""
        result = self.process_query(command)
        if result.message:
            self.speech_processor.speak(result.message, result.emotion)
        return result

# === UTILITY FUNCTIONS ===
def check_system_requirements():
    """Check if system meets requirements"""
    requirements = {
        "Python Version": platform.python_version(),
        "OS": platform.system(),
        "Processor": platform.processor(),
        "RAM": f"{psutil.virtual_memory().total / (1024**3):.1f} GB",
        "CPU Cores": psutil.cpu_count()
    }
    
    print("\n" + "═"*50)
    print("SYSTEM REQUIREMENTS CHECK")
    print("-"*50)
    for key, value in requirements.items():
        print(f"{key}: {value}")
    print("═"*50 + "\n")
    
    # Check for GPU
    try:
        gpus = GPUtil.getGPUs()
        if gpus:
            print(f"GPU Detected: {gpus[0].name}")
    except:
        print("No GPU detected or GPU library not available")

def setup_assistant():
    """First-time setup wizard"""
    print("\n" + "🎯"*20)
    print("ULTIMATE VOICE ASSISTANT SETUP WIZARD")
    print("🎯"*20)
    
    # Create necessary directories
    directories = [
        AdvancedConfig.VOICE_PROFILES_DIR,
        AdvancedConfig.VOICE_SAMPLES_DIR,
        os.path.join(AdvancedConfig.BASE_DIR, "logs"),
        os.path.join(AdvancedConfig.BASE_DIR, "data")
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    # Check for required files
    required_files = [
        AdvancedConfig.INTENTS_FILE,
        AdvancedConfig.MODEL_FILE
    ]
    
    for file in required_files:
        if not os.path.exists(file):
            print(f"⚠ Missing: {file}")
    
    print("\nSetup complete! You can now run the assistant.")
    print("="*60)

# === MAIN EXECUTION ===
if __name__ == "__main__":
    try:
        # Check system
        check_system_requirements()
        
        # Setup if first run
        if not os.path.exists(AdvancedConfig.MEMORY_FILE):
            setup_assistant()
        
        # Create and run assistant
        assistant = UltimateVoiceAssistant()
        
        # Authenticate
        if assistant.authenticate_user():
            # Run interactive session
            assistant.run_interactive()
        else:
            print("Authentication failed. Exiting...")
            
    except KeyboardInterrupt:
        print("\n\nAssistant terminated by user.")
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        logging.exception("Fatal error occurred")
        
        # Try to speak error
        try:
            engine = pyttsx3.init()
            engine.say("A critical error occurred. Please check the logs.")
            engine.runAndWait()
        except:
            pass

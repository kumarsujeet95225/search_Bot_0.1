# Search Bot Voice Assistant - Setup & Run Guide

## Overview
This is an advanced voice assistant with the following features:
- Voice authentication and recognition
- Speech-to-text and text-to-speech
- Intent classification and emotion detection
- Web search, messaging, weather, news
- Application launching and system control
- Secure encrypted memory
- Multi-language support (English/Hindi)

## Prerequisites

### 1. Python Installation
- Python 3.8 or higher
- Ensure Python is added to your system PATH

### 2. Audio Setup
- Working microphone
- Audio speakers/headphones
- Windows Audio Service running

### 3. API Keys (Optional but recommended)
- OpenWeatherMap API key (for weather)
- Wolfram Alpha API key (for calculations)
- OpenAI API key (for AI responses)
- News API key (for news)

## Installation Steps

### Step 1: Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Install spaCy language models
python -m spacy download en_core_web_md
python -m spacy download en_core_web_lg
python -m spacy download xx_ent_wiki_sm
```

### Step 2: Voice Profile Setup
Before running the assistant, you need to create a voice profile:

```bash
# Run the enrollment script
python enroll.py
```

When prompted, enter your name (e.g., "Ankit") and speak clearly when recording your voice sample.

### Step 3: Train the Intent Model (Optional)
```bash
# Train the intent classification model
python train_intent_model.py
```

## Configuration

### 1. Update API Keys in main.py
Edit the `Config` class in `main.py` and update these keys:

```python
class Config:
    USERNAME = "YourName"  # Change to your name
    CITY = "YourCity"      # Change to your city
    WEATHER_API_KEY = "your_weather_api_key"
    WOLFRAM_ALPHA_KEY = "your_wolfram_key"
    OPENAI_KEY = "your_openai_key"
    NEWS_API_KEY = "your_news_api_key"
```

### 2. Update Contact Information
In the `Config.CONTACTS` dictionary, add your contacts:

```python
CONTACTS = {
    "contact_name": "phone_number_with_country_code",
    "maa": "+919431278255",
    "sujeet": "+916207547235"
}
```

### 3. Update Application Paths
Modify the `Config.APP_PATHS` dictionary with your application paths:

```python
APP_PATHS = {
    "vs code": r"C:\path\to\your\vscode.exe",
    "word": r"C:\path\to\your\word.exe"
}
```

## Running the Assistant

### Method 1: Direct Run
```bash
python main.py
```

### Method 2: Voice Authentication
The assistant will prompt you to speak for voice authentication. Speak clearly and naturally.

## Usage Commands

### Basic Commands
- **Time**: "What time is it?", "abhi kitna baje hai"
- **Weather**: "What's the weather?", "aaj mausam kaisa hai"
- **Search**: "Search for something", "Google something"
- **Message**: "Send message to [contact]", "WhatsApp message"

### Application Control
- **Open Apps**: "Open VS Code", "Launch Chrome", "Start Word"
- **System**: "Take screenshot", "Lock PC", "Shutdown"

### News & Information
- **News**: "Get news", "Business news", "Technology news"
- **Calculations**: "Calculate 2+2", "What is the square root of 16"

### Exit
- **Stop**: "Exit", "Stop", "Bye", "band ho ja"

## Troubleshooting

### Common Issues

1. **Microphone not working**
   - Check Windows microphone permissions
   - Ensure microphone is set as default device
   - Test microphone in Windows Sound settings

2. **Speech recognition errors**
   - Ensure stable internet connection (uses Google Speech API)
   - Speak clearly and not too fast
   - Reduce background noise

3. **Voice authentication fails**
   - Re-run `python enroll.py` to create a new voice profile
   - Speak the same way you did during enrollment
   - Ensure good audio quality during enrollment

4. **Import errors**
   - Run `pip install -r requirements.txt` again
   - Check Python version compatibility
   - Install spaCy models: `python -m spacy download en_core_web_md`

5. **API errors**
   - Verify API keys are correct
   - Check internet connection
   - Some features may not work without valid API keys

### File Structure
```
search_Bot/
├── main.py                 # Main application
├── voice_recognizer.py     # Voice authentication
├── intent_classifier.py    # Intent detection
├── emotion_detector.py     # Emotion analysis
├── memory_handler.py       # Secure memory
├── learning_handler.py     # Learning system
├── enroll.py              # Voice enrollment
├── train_intent_model.py  # Model training
├── voice_profiles/        # Voice profiles
├── voice_samples/         # Voice samples
├── intents.json          # Intent definitions
├── memory.json           # Memory data
└── requirements.txt      # Dependencies
```

## Advanced Features

### 1. Learning System
The assistant learns from your interactions and improves over time.

### 2. Secure Memory
Your conversations and preferences are encrypted and stored securely.

### 3. Multi-modal Emotion Detection
Detects emotions from both text and voice input.

### 4. Context Awareness
Remembers recent conversation context for better responses.

## Security Notes

- Voice profiles are stored locally and encrypted
- Memory files use Fernet encryption
- API keys should be kept secure
- The assistant requires voice authentication to start

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all dependencies are installed correctly
3. Ensure your system meets the prerequisites
4. Check Windows audio settings and permissions

## Version Information
- Version: 2.0
- Last Updated: Current
- Python Compatibility: 3.8+
- OS Compatibility: Windows 10/11

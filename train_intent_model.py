import spacy
import joblib
from sklearn.linear_model import LogisticRegression
import numpy as np

# Sample data
commands = [
    "open whatsapp", "start whatsapp", "launch whatsapp",
    "what is the time", "tell me time", "abhi kya samay hai",
    "what's the weather", "aaj ka mausam kaisa hai",
    "search google", "search video",
    "send message to sujit", "send whatsapp to maa",
    "close c drive", "close explorer", "shutdown explorer",
    "stop", "exit", "sleep", "band ho ja", "no work", "koi kaam nahi",
    "open vs code", "launch vs code"
]
intents = [
    "open_whatsapp", "open_whatsapp", "open_whatsapp",
    "get_time", "get_time", "get_time",
    "get_weather", "get_weather",
    "search_google", "search_google",
    "send_message", "send_message",
    "close_drive", "close_drive", "close_drive",
    "stop", "stop", "stop", "stop", "stop", "stop",
    "open_app", "open_app"
]
{
  "intents": [
    {
      "tag": "open_app",
      "patterns": ["open c drive", "open d drive", "open vs code", "launch app"]
    },
    {
      "tag": "close_drive",
      "patterns": ["close drive", "band karo", "shutdown drive"]
    }
  ]
}

# Load spaCy model
nlp = spacy.load("en_core_web_md")

# Convert to vectors
X = np.array([nlp(text).vector for text in commands])
y = intents

# Train logistic regression
clf = LogisticRegression(max_iter=1000)
clf.fit(X, y)

# Save model
joblib.dump(clf, "intent_model.pkl")
print("✅ Trained and saved new intent_model.pkl using spaCy vectors.")

import json
import spacy
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# Load intents
with open("intents.json", "r", encoding="utf-8") as f:
    intents = json.load(f)

# Use medium spaCy model
nlp = spacy.load("en_core_web_md")  # 300-dim vectors

X = []
y = []

for intent in intents["intents"]:
    tag = intent["tag"]
    for pattern in intent.get("patterns", []):
        doc = nlp(pattern)
        X.append(doc.vector)
        y.append(tag)

# Encode target labels
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# Train classifier
clf = LogisticRegression(max_iter=1000)
clf.fit(X, y_encoded)

# Save model & label encoder
joblib.dump(clf, "intent_model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("✅ Trained and saved intent_model.pkl with 300D vectors.")



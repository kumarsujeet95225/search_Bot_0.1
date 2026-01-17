import os
import numpy as np
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import joblib
from extract_features import extract_mfcc

def train_voice_model():
    X, y = [], []
    voice_dir = "voices"
    
    for file in os.listdir(voice_dir):
        if file.endswith(".wav"):
            label = file.split("_")[0]
            path = os.path.join(voice_dir, file)
            mfcc = extract_mfcc(path)
            X.append(mfcc)
            y.append(label)

    clf = SVC(kernel="linear", probability=True)
    clf.fit(X, y)
    
    joblib.dump(clf, "voice_model.pkl")
    print("✅ Model trained and saved as 'voice_model.pkl'")

if __name__ == "__main__":
    train_voice_model()

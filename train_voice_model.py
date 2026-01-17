# train_voice_model.py

import os
import numpy as np
import librosa
import joblib
from sklearn.svm import SVC

def extract_mfcc(file_path):
    y, sr = librosa.load(file_path, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)

def main():
    voices = []
    labels = []

    data_path = "voice_samples"

    for person_name in os.listdir(data_path):
        person_folder = os.path.join(data_path, person_name)
        if not os.path.isdir(person_folder):
            continue

        for file in os.listdir(person_folder):
            if file.endswith(".wav"):
                file_path = os.path.join(person_folder, file)
                try:
                    features = extract_mfcc(file_path)
                    voices.append(features)
                    labels.append(person_name)
                    print(f"[✅] Loaded: {file_path}")
                except Exception as e:
                    print(f"[❌] Error with file {file_path}: {e}")

    if len(set(labels)) < 2:
        print("[❌] Kam se kam 2 alag labels (users) hone chahiye.")
        return

    model = SVC(probability=True)
    model.fit(voices, labels)

    joblib.dump(model, "voice_model.pkl")
    print("✅ voice_model.pkl saved successfully.")

if __name__ == "__main__":
    main()


import os
import numpy as np
import librosa
import joblib
import sounddevice as sd
import scipy.io.wavfile as wav
from sklearn.metrics.pairwise import cosine_similarity
import speech_recognition as sr


class AdvancedVoiceRecognizer:
    def __init__(self, profile_folder="voice_profiles"):
        self.profile_folder = profile_folder
        self.sr = 22050  # Sampling rate
        self.duration = 3  # Recording duration in seconds

        if not os.path.exists(self.profile_folder):
            os.makedirs(self.profile_folder)

        self.model = self._load_profiles()

    def _record_audio(self):
        print("🎤 Speak now...")
        recording = sd.rec(int(self.duration * self.sr), samplerate=self.sr, channels=1)
        sd.wait()
        filename = "temp_voice.wav"
        wav.write(filename, self.sr, recording)
        return filename

    def _extract_features(self, file_path):
        y, sr = librosa.load(file_path)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)
        return np.mean(mfcc.T, axis=0)

    def _load_profiles(self):
        profiles = {}
        for file in os.listdir(self.profile_folder):
            if file.endswith(".npy"):
                name = file.replace(".npy", "")
                vec = np.load(os.path.join(self.profile_folder, file))
                profiles[name] = vec
        return profiles

    def authenticate(self):
        file = self._record_audio()
        features = self._extract_features(file)
        best_match = None
        best_score = 0.0

        for name, stored_vec in self.model.items():
            score = cosine_similarity([features], [stored_vec])[0][0]
            if score > best_score:
                best_score = score
                best_match = name

        os.remove(file)
        return best_match, round(best_score, 2)

    def enroll(self, name):
        print(f"🎙 Say something to enroll as '{name}'...")
        file = self._record_audio()
        features = self._extract_features(file)
        np.save(os.path.join(self.profile_folder, f"{name}.npy"), features)
        print(f"[✅] Voice profile saved for {name}")

    def recognize_speech_to_text(self, timeout=5):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("🎤 Adjusting for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎤 Listening...")
            try:
                audio = recognizer.listen(source, timeout=timeout)
                print("🔍 Recognizing...")
                text = recognizer.recognize_google(audio, language="en-IN")
                print(f"[✅] Recognized: {text}")
                return text
            except sr.WaitTimeoutError:
                print("[⏰] Listening timed out. Try again.")
                return None
            except sr.UnknownValueError:
                print("[❌] Could not understand audio.")
                return None
            except sr.RequestError as e:
                print(f"[❌] Recognition error: {e}")
                return None



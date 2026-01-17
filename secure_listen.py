# secure_listen.py
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
from sklearn.metrics.pairwise import cosine_similarity
import os

def verify_ankit_voice():
    # Record
    fs = 44100
    duration = 3
    print("🎤 Speak something...")
    voice = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()

    # Save temp
    wav.write("temp_input.wav", fs, voice)

    # Load both
    fs1, a = wav.read("ankit_voice.wav")
    fs2, b = wav.read("temp_input.wav")

    # Reshape to same
    a = a.flatten()[:min(len(a), len(b))].reshape(1, -1)
    b = b.flatten()[:min(len(a.flatten()), len(b))].reshape(1, -1)

    # Similarity
    score = cosine_similarity(a, b)[0][0]
    print("🔍 Similarity Score:", score)

    return score > 0.9

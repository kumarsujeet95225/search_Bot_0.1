# record_voice.py (temporarily modify this)
import sounddevice as sd
from scipy.io.wavfile import write

fs = 44100  # Sample rate
seconds = 4  # Duration

print("🎙️ Bolna start karo: 'Hello, I am Ankit'")
recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

filename = input("📁 Filename to save (e.g., ankit_voice2.wav): ")
write(filename, fs, recording)
print(f"✅ Awaaz save ho gayi as '{filename}'")



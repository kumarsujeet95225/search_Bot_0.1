# record_voice_sample.py
import sounddevice as sd
import soundfile as sf
import os

def record_voice(name, file_num):
    fs = 44100  # sample rate
    duration = 3  # seconds
    print(f"🎙 Recording for {name} - File {file_num}")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    folder = os.path.join("voice_samples", name)
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, f"{name}{file_num}.wav")
    sf.write(file_path, recording, fs)
    print(f"[✅] Saved: {file_path}")

if __name__ == "__main__":
    name = input("👤 Enter your name: ").strip()
    for i in range(1, 3):
        record_voice(name, i)

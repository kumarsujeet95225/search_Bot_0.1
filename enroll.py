# enroll.py
from voice_recognizer import AdvancedVoiceRecognizer

name = input("Enter your name (e.g., Ankit): ")

vr = AdvancedVoiceRecognizer()
vr.enroll(name)

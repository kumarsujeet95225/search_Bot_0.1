# memory_handler.py
import json
import os
from cryptography.fernet import Fernet

class SecureMemoryManager:
    def __init__(self, filepath, key_file="memory_key.key"):
        self.filepath = filepath
        self.key_file = key_file
        self.memory = {}

        if os.path.exists(self.key_file):
            self.key = self._load_key()
        else:
            self.key = Fernet.generate_key()
            self._save_key()

        self.cipher = Fernet(self.key)

        if os.path.exists(self.filepath):
            self.load()
        else:
            self.save()

    def _load_key(self):
        with open(self.key_file, "rb") as f:
            return f.read()

    def _save_key(self):
        with open(self.key_file, "wb") as f:
            f.write(self.key)

    def save(self):
        try:
            encrypted = self.cipher.encrypt(json.dumps(self.memory).encode())
            with open(self.filepath, "wb") as f:
                f.write(encrypted)
        except Exception as e:
            print(f"[❌] Failed to save memory: {e}")

    def load(self):
        try:
            with open(self.filepath, "rb") as f:
                encrypted = f.read()
            decrypted = self.cipher.decrypt(encrypted).decode()
            self.memory = json.loads(decrypted)
        except Exception as e:
            print(f"[❌] Failed to load memory: {e}")
            self.memory = {}

    def get(self, key, default=None):
        return self.memory.get(key, default)

    def set(self, key, value):
        self.memory[key] = value
        self.save()

    def update(self, data: dict):
        self.memory.update(data)
        self.save()


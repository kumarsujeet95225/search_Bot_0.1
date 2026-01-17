#!/usr/bin/env python3
"""
Quick Start Script for Search Bot Voice Assistant
This script helps you get started quickly with the voice assistant.
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies!")
        return False

def install_spacy_models():
    """Install spaCy language models"""
    models = ["en_core_web_md", "en_core_web_lg", "xx_ent_wiki_sm"]
    
    for model in models:
        print(f"📥 Installing spaCy model: {model}")
        try:
            subprocess.check_call([sys.executable, "-m", "spacy", "download", model])
            print(f"✅ {model} installed successfully!")
        except subprocess.CalledProcessError:
            print(f"⚠️  Warning: Failed to install {model}")
            print("You can install it manually later with:")
            print(f"python -m spacy download {model}")

def check_voice_profile():
    """Check if voice profile exists"""
    voice_profiles_dir = "voice_profiles"
    if os.path.exists(voice_profiles_dir):
        profiles = [f for f in os.listdir(voice_profiles_dir) if f.endswith('.npy')]
        if profiles:
            print(f"✅ Found voice profiles: {', '.join(profiles)}")
            return True
    
    print("⚠️  No voice profiles found!")
    print("You need to create a voice profile before running the assistant.")
    print("Run: python enroll.py")
    return False

def main():
    """Main setup function"""
    print("🚀 Search Bot Voice Assistant - Quick Start")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Install spaCy models
    install_spacy_models()
    
    # Check voice profile
    has_voice_profile = check_voice_profile()
    
    print("\n" + "=" * 50)
    print("🎯 Setup Summary:")
    print("✅ Dependencies installed")
    print("✅ spaCy models installed")
    
    if has_voice_profile:
        print("✅ Voice profile found")
        print("\n🎉 Ready to run! Execute: python main.py")
    else:
        print("⚠️  Voice profile needed")
        print("\n📋 Next steps:")
        print("1. Run: python enroll.py")
        print("2. Follow the voice enrollment process")
        print("3. Then run: python main.py")
    
    print("\n📖 For detailed setup instructions, see SETUP_GUIDE.md")

if __name__ == "__main__":
    main()

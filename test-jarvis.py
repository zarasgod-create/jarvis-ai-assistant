#!/usr/bin/env python3
"""
Test script for Jarvis components
"""
import os
import pyttsx3
from openai import OpenAI

def test_tts():
    """Test text-to-speech functionality"""
    print("🔊 Testing text-to-speech...")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices:
            print(f"✅ Found {len(voices)} voices available")
            for i, voice in enumerate(voices[:3]):  # Show first 3 voices
                print(f"  {i+1}. {voice.name} - {voice.id}")
        else:
            print("⚠️  No voices found")
        
        print("🗣️  Testing speech (you should hear this)...")
        engine.say("Hello! This is a test of the Jarvis text-to-speech system.")
        engine.runAndWait()
        print("✅ Text-to-speech test complete")
        return True
    except Exception as e:
        print(f"❌ TTS Error: {e}")
        return False

def test_openai():
    """Test OpenAI API connection"""
    print("\n🤖 Testing OpenAI API connection...")
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ OPENAI_API_KEY not found in environment")
        return False
    
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Jarvis. Respond with a short greeting."},
                {"role": "user", "content": "Hello Jarvis, are you working?"}
            ],
            max_tokens=50
        )
        
        ai_response = response.choices[0].message.content
        print(f"✅ OpenAI API test successful!")
        print(f"🤖 Jarvis says: {ai_response}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API Error: {e}")
        return False

def test_microphone():
    """Test microphone availability"""
    print("\n🎤 Testing microphone...")
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        
        # List available microphones
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✅ Found {len(mic_list)} microphones:")
        for i, name in enumerate(mic_list[:5]):  # Show first 5
            print(f"  {i}. {name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Microphone Error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 JARVIS SYSTEM TEST")
    print("=" * 60)
    
    results = []
    
    # Test components
    results.append(("Text-to-Speech", test_tts()))
    results.append(("OpenAI API", test_openai()))
    results.append(("Microphone", test_microphone()))
    
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS:")
    print("=" * 60)
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20} {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    if all_passed:
        print("🎉 ALL TESTS PASSED! Jarvis is ready to run!")
        print("\nTo start Jarvis, run:")
        print("  python jarvis.py")
        print("\nThen say 'Hey Jarvis' to activate!")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()

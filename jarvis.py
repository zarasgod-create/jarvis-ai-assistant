import speech_recognition as sr
import pyttsx3
import openai
import os
import threading
import time
import sys
from datetime import datetime

class JarvisAssistant:
    def __init__(self):
        """Initialize the voice-activated assistant"""
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.tts_engine = pyttsx3.init()
        self.setup_tts()
        
        # Initialize OpenAI
        self.setup_openai()
        
        # Wake word settings
        self.wake_words = ["jarvis", "hey jarvis", "hello jarvis"]
        self.is_listening = False
        self.is_active = False
        
        print("Jarvis Assistant initialized successfully!")
        self.speak("Hello! I'm Jarvis, your voice-activated assistant. Say 'Hey Jarvis' to activate me.")
    
    def setup_tts(self):
        """Configure text-to-speech settings"""
        # Set voice properties
        voices = self.tts_engine.getProperty('voices')
        if voices:
            # Try to use a male voice if available
            for voice in voices:
                if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
        
        # Set speech rate and volume
        self.tts_engine.setProperty('rate', 180)  # Speed of speech
        self.tts_engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
    
    def setup_openai(self):
        """Setup OpenAI API"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            print("Warning: OPENAI_API_KEY environment variable not set!")
            print("Please set it using: $env:OPENAI_API_KEY = 'your-api-key'")
            self.speak("Warning: OpenAI API key not configured. Please set the OPENAI_API_KEY environment variable.")
        else:
            openai.api_key = api_key
            print("OpenAI API configured successfully!")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Jarvis: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen_for_wake_word(self):
        """Continuously listen for wake word"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
        
        print("Listening for wake word...")
        
        while True:
            try:
                with self.microphone as source:
                    # Listen for wake word with shorter timeout
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                
                # Recognize speech
                text = self.recognizer.recognize_google(audio).lower()
                print(f"Heard: {text}")
                
                # Check for wake word
                for wake_word in self.wake_words:
                    if wake_word in text:
                        print("Wake word detected!")
                        self.speak("Yes? How can I help you?")
                        self.is_active = True
                        self.handle_command()
                        break
                        
            except sr.UnknownValueError:
                # No speech detected, continue listening
                pass
            except sr.RequestError as e:
                print(f"Speech recognition error: {e}")
                time.sleep(1)
            except sr.WaitTimeoutError:
                # Timeout, continue listening
                pass
    
    def listen_for_command(self):
        """Listen for a command after wake word"""
        try:
            with self.microphone as source:
                print("Listening for command...")
                self.speak("I'm listening...")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            command = self.recognizer.recognize_google(audio)
            print(f"Command received: {command}")
            return command
            
        except sr.UnknownValueError:
            self.speak("I didn't catch that. Could you repeat?")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            self.speak("Sorry, I'm having trouble with speech recognition.")
            return None
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Say 'Hey Jarvis' to try again.")
            return None
    
    def get_ai_response(self, prompt):
        """Get response from OpenAI"""
        try:
            # Try with newer OpenAI client first
            try:
                from openai import OpenAI
                client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
                response = client.chat.completions.create(
                    model="gpt-4o-mini",  # Using the latest efficient model
                    messages=[
                        {
                            "role": "system", 
                            "content": "You are Jarvis, a sophisticated AI assistant like from Iron Man. Keep responses concise but informative (under 100 words). Be helpful, professional, and slightly witty. You can answer questions, help with tasks, and have conversations."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=200,
                    temperature=0.7
                )
                return response.choices[0].message.content.strip()
            except ImportError:
                # Fall back to older API
                response = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system", 
                            "content": "You are Jarvis, a sophisticated AI assistant like from Iron Man. Keep responses concise but informative (under 100 words). Be helpful, professional, and slightly witty. You can answer questions, help with tasks, and have conversations."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=200,
                    temperature=0.7
                )
                return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return "I'm having trouble connecting to my AI services right now. Please try again later."
    
    def handle_command(self):
        """Handle voice commands"""
        command = self.listen_for_command()
        
        if not command:
            self.is_active = False
            return
        
        command_lower = command.lower()
        
        # Handle built-in commands
        if any(word in command_lower for word in ["goodbye", "exit", "quit", "stop"]):
            self.speak("Goodbye! Have a great day!")
            sys.exit(0)
        
        elif any(word in command_lower for word in ["time", "what time"]):
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
        
        elif any(word in command_lower for word in ["date", "what date", "today"]):
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            self.speak(f"Today is {current_date}")
        
        elif "sleep" in command_lower or "standby" in command_lower:
            self.speak("Going to sleep mode. Say 'Hey Jarvis' to wake me up.")
        
        else:
            # Send to AI for general questions
            self.speak("Let me think about that...")
            ai_response = self.get_ai_response(command)
            self.speak(ai_response)
        
        self.is_active = False
    
    def run(self):
        """Main loop to run the assistant"""
        try:
            self.listen_for_wake_word()
        except KeyboardInterrupt:
            print("\nShutting down Jarvis...")
            self.speak("Shutting down. Goodbye!")
            sys.exit(0)

def main():
    """Main function to start Jarvis"""
    print("=" * 50)
    print("🤖 JARVIS - Voice Activated Assistant")
    print("=" * 50)
    print("Instructions:")
    print("- Say 'Hey Jarvis' or 'Jarvis' to activate")
    print("- Ask questions or give commands")
    print("- Say 'goodbye' or 'exit' to quit")
    print("- Press Ctrl+C to force quit")
    print("=" * 50)
    
    # Check for required environment variables
    if not os.getenv('OPENAI_API_KEY'):
        print("\n⚠️  WARNING: OPENAI_API_KEY not found!")
        print("Set it using: $env:OPENAI_API_KEY = 'your-api-key-here'")
        print("You can still use basic functions without it.\n")
    
    try:
        jarvis = JarvisAssistant()
        jarvis.run()
    except Exception as e:
        print(f"Error starting Jarvis: {e}")
        print("Make sure you have installed all required packages:")
        print("pip install speechrecognition pyttsx3 openai pyaudio")

if __name__ == "__main__":
    main()

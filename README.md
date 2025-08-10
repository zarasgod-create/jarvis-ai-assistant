# 🤖 Jarvis - Voice Activated LLM Assistant

A voice-activated AI assistant powered by OpenAI's GPT, similar to Microsoft's Jarvis concept. This assistant can listen for voice commands, process them using AI, and respond with speech.

## ✨ Features

- **Voice Activation**: Wake the assistant by saying "Hey Jarvis" or "Jarvis"
- **Speech Recognition**: Converts your voice to text using Google's speech recognition
- **AI-Powered Responses**: Uses OpenAI's GPT for intelligent conversations
- **Text-to-Speech**: Responds with natural voice synthesis
- **Built-in Commands**: Time, date, and system controls
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### 1. Install Python
Make sure Python 3.7+ is installed on your system:
- **Windows**: Download from [Microsoft Store](ms-windows-store://search/?query=python) or [python.org](https://python.org)
- **macOS**: Use `brew install python` or download from python.org
- **Linux**: Use your package manager (e.g., `sudo apt install python3`)

### 2. Set Up OpenAI API Key
1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Set the environment variable:
   ```powershell
   # Windows PowerShell
   $env:OPENAI_API_KEY = "your-api-key-here"
   
   # Windows Command Prompt
   set OPENAI_API_KEY=your-api-key-here
   
   # macOS/Linux
   export OPENAI_API_KEY="your-api-key-here"
   ```

### 3. Run Setup Script
```powershell
# Navigate to the project directory
cd jarvis-assistant

# Run the setup script (Windows)
.\setup.ps1

# Or install manually
pip install -r requirements.txt
```

### 4. Start Jarvis
```bash
python jarvis.py
```

## 🎤 How to Use

1. **Start the assistant**: Run `python jarvis.py`
2. **Wake up Jarvis**: Say "Hey Jarvis", "Jarvis", or "Hello Jarvis"
3. **Give commands**: After hearing the activation sound, speak your command
4. **Built-in commands**:
   - "What time is it?" - Get current time
   - "What's the date?" - Get current date
   - "Sleep" or "Standby" - Put assistant to sleep
   - "Goodbye", "Exit", or "Quit" - Shut down

## 🔧 Configuration

### Voice Settings
The assistant uses your system's default microphone and speakers. You can modify voice settings in the `setup_tts()` method:

```python
# Adjust speech rate (words per minute)
self.tts_engine.setProperty('rate', 180)

# Adjust volume (0.0 to 1.0)
self.tts_engine.setProperty('volume', 0.9)
```

### Wake Words
You can customize wake words by modifying the `wake_words` list:

```python
self.wake_words = ["jarvis", "hey jarvis", "hello jarvis", "computer"]
```

## 📋 Requirements

- Python 3.7+
- Microphone
- Speakers or headphones
- Internet connection (for speech recognition and AI)
- OpenAI API key

### Python Packages
- `speechrecognition` - Voice input processing
- `pyttsx3` - Text-to-speech output
- `openai` - AI conversation capabilities
- `pyaudio` - Audio input/output handling
- `requests` - HTTP requests

## 🔊 Troubleshooting

### Common Issues

**1. "No module named 'speech_recognition'"**
```bash
pip install speechrecognition
```

**2. "No module named 'pyaudio'"**
- **Windows**: Download wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- **macOS**: `brew install portaudio && pip install pyaudio`
- **Linux**: `sudo apt-get install python3-pyaudio`

**3. "Microphone not working"**
- Check Windows microphone permissions
- Test microphone in other applications
- Try different microphone devices

**4. "Speech recognition not working"**
- Check internet connection (uses Google's API)
- Speak clearly and close to microphone
- Reduce background noise

**5. "OpenAI API errors"**
- Verify API key is correct
- Check API quota and billing
- Ensure environment variable is set

### Advanced Configuration

**Custom AI Behavior**
Modify the system prompt in `get_ai_response()`:

```python
"content": "You are Jarvis, a helpful AI assistant. Be concise and professional."
```

**Microphone Sensitivity**
Adjust listening parameters:

```python
# In listen_for_wake_word()
audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
```

## 🤝 Contributing

Feel free to contribute by:
- Adding new voice commands
- Improving speech recognition accuracy
- Adding support for different LLM providers
- Creating better error handling

## 📄 License

This project is open source and available under the MIT License.

## 🔗 Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [SpeechRecognition Library](https://pypi.org/project/SpeechRecognition/)
- [pyttsx3 Documentation](https://pyttsx3.readthedocs.io/)

---

**Note**: This assistant requires microphone permissions and an internet connection for full functionality. The OpenAI API key is required for AI responses but basic commands (time, date) work without it.

# this file will handle the speech recognition and synthesis
# ────────────────────────────────────────
#  speech.py — Voice Input & Output
# ─────────────────────────────────────────

import pyttsx3
import speech_recognition as sr
import config 
import re
import time

def build_tts_engine():
    """
    Initializes and configures the text-to-speech engine.
    Returns the configured engine object.
    """

    engine = pyttsx3.init()

    # Set the speaking rate and volume from config 
    engine.setProperty("rate", config.TTS_RATE)
    engine.setProperty("volume", config.TTS_VOLUME)

    # Try to select a preferred voice 
    voices = engine.getProperty("voices")
    for voice in voices:
        if "zira" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            break

    return engine


def speak(text: str):
    """
    Reinitializes the TTS Engine on each call.
    This resolves the Windows COM conflict with PyAudio.
    """
    
    print(f"{config.ASSISTANT_NAME}: {text}")
    text = clean_text(text)

    engine = pyttsx3.init()
    engine.setProperty("rate", config.TTS_RATE)
    engine.setProperty("volume", config.TTS_VOLUME)

    voices = engine.getProperty("voices")
    for voice in voices:
        if "zira" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            break
    
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def build_recognizer():
    """
    Initializes and returns the speech recognizer 
    and microphone objects.
    """
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    # adjusting the recognizer sensitivity
    # This controls how much background noise is ignored
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 0.8

    return recognizer, microphone

def listen(recognizer : sr.Recognizer, microphone: sr.Microphone) -> str | None:
    """
    Opens the microphone, listens for speech, and returns
    the transcribed text, Returns None if nothing was heard
    or if an error occurred.
    """
    with microphone as source:
        print("\n🎙️   Listening...")

        # Calibrating ambient noise before listening
        recognizer.adjust_for_ambient_noise(source, duration = 0.5)

        try:
            # wait for speech within the timeout window
            audio = recognizer.listen(
                source,
                timeout=config.LISTEN_TIMEOUT,
                phrase_time_limit=10
            )
        except sr.WaitTimeoutError:
            print("⏱️   No Speech Detected.") 
            return None
    # Give windows time to fully release the audio device
    time.sleep(0.5)

    # Send audio to Google's Speech-To-Text Service
    try:
        text = recognizer.recognize_google(audio)
        print(f" 👤 You: {text}")
        return text

    except sr.UnknownValueError:
        print("❓ Could Not Understand Audio.")
        return None

    except sr.RequestError as e:
        print(f"⚠️ Speech recognition service error: {e}")
        return None    

def clean_text(text: str) -> str:
    """
    Removes markdown and special characters that
    cause pyttsx3 to skip speaking on Windows.
    """
    # Remove markdown bold and italics
    text = re.sub(r'\*+', '', text)
    # Remove markdown headers
    text = re.sub(r'#+\s', '', text)
    # Remove bullet points
    text = re.sub(r'[-•]\s', '', text)
    # Remove extra newlines and replace with a pause
    text = re.sub(r'\n+', '. ', text)
    # Remove any remaining special characters
    text = re.sub(r'[^\w\s\.\,\?\!\-\'"]', '', text)

    return text.strip()
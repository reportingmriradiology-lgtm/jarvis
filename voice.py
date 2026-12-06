"""Awaaz sunna (mic) aur bolna (speaker)."""
import shutil
import subprocess

import config


def _termux():
    return shutil.which("termux-speech-to-text") is not None


def listen() -> str:
    """Mic se suno aur text lautao. Kuch na mile to khali string."""
    if _termux():
        try:
            r = subprocess.run(["termux-speech-to-text"], capture_output=True,
                               text=True, timeout=30)
            return r.stdout.strip()
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return ""

    # Desktop ya dusre system ke liye fallback
    try:
        import speech_recognition as sr
    except ImportError:
        return input("Aap (type karo): ").strip()

    rec = sr.Recognizer()
    with sr.Microphone() as src:
        rec.adjust_for_ambient_noise(src, duration=0.5)
        print("🎙  Sun raha hoon...")
        try:
            audio = rec.listen(src, timeout=8, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            return ""
    try:
        return rec.recognize_google(audio, language=config.LANG).strip()
    except Exception:
        return ""


def speak(text: str) -> None:
    """Jarvis ka jawab bolo aur screen par bhi print karo."""
    print(f"🤖 {text}")
    if shutil.which("termux-tts-speak"):
        subprocess.run(["termux-tts-speak", "-l", config.TTS_LANG, text])
        return
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass  # awaaz nahi chali to sirf text dikhega

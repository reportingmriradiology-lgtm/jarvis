#!/usr/bin/env python3
"""Jarvis: phone ka personal voice assistant.

Chalane ke liye (Termux mein):  python main.py
"""
import config
from actions import handle
from voice import listen, speak


def strip_wake(text):
    """Wake word hai ya nahi check karo. Return: (bina wake word ka text, sunna hai ya nahi)."""
    if not config.WAKE_WORDS:
        return text, True
    for w in config.WAKE_WORDS:
        if w in text:
            return text.replace(w, "", 1).strip(), True
    return text, False


def main():
    speak("Jarvis online hai. Boliye, sir.")
    while True:
        text = listen().lower()
        if not text:
            continue

        text, awake = strip_wake(text)
        if not awake:
            continue
        if not text:
            speak("Haan, boliye.")
            continue

        if any(w in text for w in config.EXIT_WORDS):
            speak("Theek hai, band ho raha hoon.")
            break

        speak(handle(text))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nJarvis band.")

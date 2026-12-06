"""Jarvis ke kaam: bola hua text phone ke action mein badalna."""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import webbrowser
from urllib.parse import quote_plus

import config


def _run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def _has(text, *words):
    return any(w in text for w in words)


def _missing(tool):
    return (f"{tool} nahi mila. Termux mein 'pkg install termux-api' chalao "
            "aur Play Store/F-Droid se Termux:API app bhi install karo.")


def open_url(url):
    if shutil.which("termux-open-url"):
        _run(["termux-open-url", url])
    else:
        webbrowser.open(url)
    return "Khol diya."


def open_app(name):
    if not shutil.which("am"):
        return "App kholna sirf Android (Termux) par chalta hai."
    pkg = config.APPS[name]
    r = _run(["am", "start", "-a", "android.intent.action.MAIN",
              "-c", "android.intent.category.LAUNCHER", "-p", pkg])
    if r is None or r.returncode != 0:
        return f"{name} nahi khul paya. Shayad app install nahi hai."
    return f"{name} khol raha hoon."


def battery():
    if not shutil.which("termux-battery-status"):
        return _missing("termux-battery-status")
    r = _run(["termux-battery-status"])
    try:
        d = json.loads(r.stdout)
        return f"Battery {d['percentage']} percent hai, status {d['status'].lower()}."
    except Exception:
        return "Battery ki jaankari nahi mil payi."


def take_photo(front=False):
    if not shutil.which("termux-camera-photo"):
        return _missing("termux-camera-photo")
    folder = os.path.expanduser(config.PHOTO_DIR)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, dt.datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg")
    _run(["termux-camera-photo", "-c", "1" if front else "0", path])
    if not os.path.exists(path):
        return "Camera nahi khul paya. Camera permission check karo."
    return f"{'Selfie' if front else 'Photo'} save ho gayi: {path}"


def torch(on: bool):
    if not shutil.which("termux-torch"):
        return _missing("termux-torch")
    _run(["termux-torch", "on" if on else "off"])
    return "Torch chalu kar di." if on else "Torch band kar di."


def call(text):
    m = re.search(r"\+?\d[\d\s-]{5,}\d", text)
    if not m:
        return "Number bolo, jaise 'call 98765 43210'."
    number = re.sub(r"[\s-]", "", m.group(0))
    if not shutil.which("termux-telephony-call"):
        return _missing("termux-telephony-call")
    _run(["termux-telephony-call", number])
    return f"{number} par call laga raha hoon."


def handle(t: str) -> str:
    """t lowercase text hai. Jawab string lautata hai."""
    if _has(t, "samay", "time", "kitne baje", "टाइम", "समय"):
        return f"Abhi {dt.datetime.now():%I:%M %p} baj rahe hain."

    if _has(t, "tarikh", "date", "aaj kya hai", "तारीख"):
        return f"Aaj {dt.datetime.now():%d %B %Y} hai."

    if _has(t, "battery", "बैटरी"):
        return battery()

    if _has(t, "photo", "camera", "selfie", "फोटो", "कैमरा", "सेल्फी"):
        return take_photo(front=_has(t, "selfie", "front", "सेल्फी"))

    if _has(t, "torch", "flashlight", "टॉर्च"):
        return torch(on=not _has(t, "band", "off", "बंद"))

    if _has(t, "call ", "कॉल"):
        return call(t)

    if _has(t, "search", "google", "dhundo", "khojo", "खोजो", "ढूंढो"):
        query = re.sub(r"\b(google|search|dhundo|khojo|karo|par|pe)\b", "", t).strip()
        return open_url("https://www.google.com/search?q=" + quote_plus(query or "news"))

    if _has(t, "khol", "open", "kholo", "खोल"):
        for name in config.APPS:
            if name in t:
                return open_app(name)
        site = re.search(r"([\w-]+\.(?:com|in|org|net|co))", t)
        if site:
            return open_url("https://" + site.group(1))
        return "Kaun sa app ya website kholna hai?"

    return "Samjha nahi, dobara boliye."

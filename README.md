# Jarvis: Phone ka personal assistant (Python + Termux)

Bolo: "Jarvis, time kya hai", "Jarvis, photo lo", "Jarvis, youtube kholo",
"Jarvis, torch on karo", "Jarvis, battery kitni hai", "Jarvis, google par python tutorial search karo",
"Jarvis, call 98765 43210".

## Setup (Android)

1. F-Droid se **Termux** aur **Termux:API** install karo (Play Store wala Termux:API purana hai, F-Droid wala behtar hai).
2. Android Settings mein Termux:API ko Microphone, Camera, Phone aur Location ki permission do.
3. Termux mein:

```bash
pkg update && pkg upgrade -y
pkg install python git termux-api -y
git clone https://github.com/APNA_USERNAME/jarvis.git
cd jarvis
python main.py
```

## Apni pasand ke changes

- `config.py` mein `APPS` mein apne apps daalo. Package name ke liye Termux mein `pm list packages | grep naam` chalao.
- `WAKE_WORDS` se wake word badlo. `[]` karoge to Jarvis hamesha sunega.
- `actions.py` mein `handle()` mein naye commands jodo.

## Agle level ke features (suggested)

- Dimaag: Claude ya Gemini API jodo, taaki Jarvis general sawalon ke jawab de sake. API key hamesha environment variable mein rakho, code mein nahi.
- Auto start: Termux:Boot se phone on hote hi Jarvis chalu ho jaye.

## Security

- API keys, personal numbers aur photos ko GitHub par push mat karo. `.gitignore` mein `jarvis_photos/` aur `.env` daalo.
- `call` command seedha call laga deta hai. Chahiye to isme confirmation step jod sakte ho.

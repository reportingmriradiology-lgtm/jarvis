# ---- Jarvis settings: yahan apni pasand badlo ----

LANG = "hi-IN"          # speech recognition ki bhasha (hi-IN, en-IN)
TTS_LANG = "hi-IN"      # Jarvis ki awaaz ki bhasha
WAKE_WORDS = ["jarvis", "जार्विस"]   # yeh bolne par hi Jarvis sune. Khali list [] = hamesha suno
PHOTO_DIR = "~/jarvis_photos"

# Jo naam aap bolte ho -> Android package name
# Package name nahi pata? Termux mein chalao: pm list packages | grep whatsapp
APPS = {
    "whatsapp": "com.whatsapp",
    "youtube": "com.google.android.youtube",
    "chrome": "com.android.chrome",
    "maps": "com.google.android.apps.maps",
    "gmail": "com.google.android.gm",
    "instagram": "com.instagram.android",
    "spotify": "com.spotify.music",
    "settings": "com.android.settings",
    "calculator": "com.google.android.calculator",
}

# Exit karne ke shabd
EXIT_WORDS = ["band karo", "bye", "exit", "so jao", "quit"]

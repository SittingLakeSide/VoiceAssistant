# ──────────────────────────────────────────
#  app_registry.py — App & Website Data
# ──────────────────────────────────────────
#  This file contains ONLY data — no logic.
#  To add a new app or website, edit this
#  file only. Never touch app_launcher.py.
# ──────────────────────────────────────────


# ── Regular Applications ────────────────────────────────────────────────────────
# Maps voice keywords to their .exe paths on your Windows machine

APPS = {
    "chrome":   r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "brave":    r"C:\Users\ANKIT\AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe",
    "cursor":   r"C:\Program Files\cursor\Cursor.exe",
    "stremio":  r"C:\Users\ANKIT\AppData\Local\Programs\LNV\Stremio-4\stremio.exe",
    "canva":    r"C:\Users\ANKIT\AppData\Local\Programs\Canva\Canva.exe",
    "edge":     r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "notepad":  r"C:\Program Files\Notepad++\notepad++.exe",
}


# ── URI Applications ────────────────────────────────────────────────────────────
# Apps that use Windows URI schemes instead of a normal .exe path
# Opened with os.startfile() instead of subprocess

URIS = {
    "settings":  "ms-settings:",
    "whatsapp":  "whatsapp:",
}


# ── PWA Applications ────────────────────────────────────────────────────────────
# Chrome Progressive Web Apps — opened via chrome_proxy.exe with an app-id
# Each entry needs a 'path' and 'args'

PWAS = {
    "claude": {
        "path": r"C:\Program Files\Google\Chrome\Application\chrome_proxy.exe",
        "args": "--profile-directory=Default --app-id=fmpnliohjhemenmnlpbfagaolkdacoja"
    }
}


# ── Websites ────────────────────────────────────────────────────────────────────
# Opened directly in your default browser using webbrowser.open()
# No path needed — just the full URL

WEBSITES = {
    "youtube":   "https://www.youtube.com",
    "facebook":  "https://www.facebook.com",
    "instagram": "https://www.instagram.com",
    "chatgpt":   "https://www.chatgpt.com",
    "chat gpt":  "https://www.chatgpt.com",
    "github":    "https://www.github.com",
}


# ── Launch Trigger Words ────────────────────────────────────────────────────────
# If any of these words appear in the spoken command,
# we treat it as an app launch request

LAUNCH_TRIGGERS = [
    "open",
    "launch",
    "start",
    "run",
    "show",
    "go to",
    "load",
]
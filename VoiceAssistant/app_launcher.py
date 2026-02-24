# ──────────────────────────────────────────
#  app_launcher.py — Application Launcher
# ──────────────────────────────────────────

import subprocess 
import webbrowser
import os
from app_registry import APPS, URIS, PWAS, WEBSITES, LAUNCH_TRIGGERS

# ____ Core Functions ___________________

def is_app_command(text: str) -> bool:
    """
    Checks if the spoken text is an app launch request
    by looking for trigger words like 'open' or 'launch'.
    """
    text_lower = text.lower()
    return any(trigger in text_lower for trigger in LAUNCH_TRIGGERS)

def extract_app_name(text: str) -> str:
    """
    Strips the trigger word from the command to isolate 
    the app name. For Example:
    'open youtube' -> 'youtube'
    'launch brave browser' -> 'brave browser'
    """

    text_lower = text.lower().strip()
    for trigger in LAUNCH_TRIGGERS:
        if trigger in text_lower:
            text_lower = text_lower.replace(trigger, "").strip()
    return text_lower

def find_match(app_name: str) -> tuple[str, str] | None:
    """
    Searches all registries for a match to the spoken app name.
    Returns a tuple of(registry_type, key) if found, None if not.
    Supports partial matching so 'you' still matches 'youtube'.
    """

    # Check each registry in order
    registries =[
        ("app", APPS),
        ("uri", URIS),
        ("pwa", PWAS),
        ("website", WEBSITES),
    ]

    for registry_type, registry in registries:
        for key in registry:

            #Exact match first
            if app_name == key:
                return (registry_type, key)

            # Partial match - spoken word is contained in key or vice versa 
            if app_name in key or key in app_name:
                return (registry_type, key)

    return None

def launch_app(text: str) -> str:
    """
    Main Function called from main.py.
    Takes the full spoken command, finds the right app.
    launcehs it, and returns a spoken response string.
    """

    app_name = extract_app_name(text)
    match = find_match(app_name)

    if match is None:
        return f"Sorry, I couldn't find an app matching {app_name} on your system."

    registry_type, key = match

    try:
        # Launch a regular execuatble 
        if registry_type == "app":
            subprocess.Popen(APPS[key])
            return f"Opening {key.title()}."

        # Launch a URI ( settings, whatsapp etc)
        elif registry_type == "uri":
            os.startfile(URIS[key])
            return f"Opening {key.title()}."

        # launch a PWA ( claude )
        elif registry_type == "pwa":
            pwa = PWAS[key]
            subprocess.Popen(f'"{pwa["path"]}"  {pwa["args"]}')
            return f"Opening {key.title()}."

        # Open a website in the browser
        elif registry_type == "website":
            webbrowser.open(WEBSITES[key])
            return f"Opening {key.title()} in your browser."

    except FileNotFoundError:
        return f"I couldn't find the {key.title()} application on your system. The path may have changed."

    except Exception as e:
        return f"I ran into a problem opening {key.title()}. {str(e)}"
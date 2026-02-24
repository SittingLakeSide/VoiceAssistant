# ──────────────────────────────────────────
#  main.py — Voice Assistant Entry Point
# ──────────────────────────────────────────

from speech import build_recognizer, speak, listen
from assistant import VoiceAssistant
from app_launcher import is_app_command, launch_app
import config
import time

# ___ EXIT COMMANDS ___________________
EXIT_COMMANDS = [
    "goodbye", "bye", "exit", "quit",
    "stop", "shut down", "turn off"
]

# _____ Consecutive error tracking ___________
# if the assistant fails too many times in a row 
# something is seriously wrong - warn the user

MAX_CONSECUTIVE_ERRORS = 5

def is_wake_word(text: str) -> bool:
    return config.ASSISTANT_NAME.lower() in text.lower()

def is_exit_command(text: str) -> bool:
    return any(cmd in text.lower()  for cmd in EXIT_COMMANDS)  


def extract_query(text: str) -> str:
    return text.lower().replace(
        config.ASSISTANT_NAME.lower(), ""
    ).strip()

def display_startup():
    """
    Prints a clean startup banner to the terminal
    So the user knows the assistant is initializing.
    """
    print("\n" + "=" * 45)
    print(f"  🎙️  {config.ASSISTANT_NAME.title()} — Voice Assistant")
    print(f"  Powered by Google Gemini {config.MODEL}")
    print("=" * 45)
    print("  ⚙️  Initializing components...")
    print(f"  🤖 Loading AI model...")
    print(f"  🎤 Setting up microphone...")
    print(f"  🔊 Configuring voice engine...")
    print("=" * 45)
    print(f"  ✅ {config.ASSISTANT_NAME.title()} is ready!")
    print(f"  💬 Say '{config.ASSISTANT_NAME.title()}' to wake me up.")
    print(f"  🛑 Say 'Goodbye' to exit.")
    print("=" * 45 + "\n")

def display_shutdown():
    """
    Prints a clean shutdown message to teh terminal
    """
    print("\n" + "=" * 45)
    print(f"  👋 {config.ASSISTANT_NAME.title()} has shut down.")
    print(f"  🕒 Thanks for using your voice assistant!")
    print("=" * 45 + "\n")

def is_help_command(text: str) -> bool:
    """
    Checks if the user is asking for help.
    """
    help_triggers = ["help", "what can you do", "commands", "capabilities"]
    return any(trigger in text.lower() for trigger in help_triggers)

def main():
    #shpw startup banner immediately
    display_startup()

    # Initialize components safely 
    try:
        recognizer, microphone = build_recognizer()
        assistant = VoiceAssistant()
    except Exception as e:
        print(f"❌ Failed to initialize assistant: {e}")
        print("Please check your API Key in config.py and TrY Again.")
        return

    speak(f"Hey! {config.ASSISTANT_NAME.title()} here, fully loaded and ready to go. Say my name whenever you need me.")

    #_______Error Counter _________
    consecutive_errors = 0

    #__main loop ______________
    while True:
        try:

            # Step 1: Listen for anything
            user_input = listen(recognizer, microphone)

            # Step 2: Nothing heard, loop back
            if user_input is None:
                continue

            # Reset error counter on successful listen
            consecutive_errors = 0

            # Step 3: check for exit command
            if is_exit_command(user_input):
                speak("Later! Have a good one.")
                display_shutdown()
                break


            # Step 4: check for wake word
            if not is_wake_word(user_input):
                continue

            # Step 5: Extract query
            query = extract_query(user_input)

            # Step 6: if only wake word was said, prompt
            if not query:
                speak("Yeah? What's up?")
                user_input = listen(recognizer, microphone)

                if user_input is None:
                    speak("I didn't catch that. Try Again.")
                    continue

                query = user_input.strip()

            # Step 7: Handle reset command
            if "reset" in query or "clear history" in query:
                assistant.reset()
                speak("Done! Clean slate. What would you like to talk about?")                
                continue

            # Step 7.5: Hnadle help command
            if is_help_command(query):
                speak(config.HELP_RESPONSE)
                continue
            
            # Step 8: Is it an app command?
            if is_app_command(query):
                print(f"🚀 Launching app for: {query}")
                response = launch_app(query)
                speak(response)
                continue

            # Step 9: Send to gemini and speak response
            print("🤔 Thinking... ")
            response = assistant.chat_with_assistant(query)
            speak(response)
            
        # ____Network Error __________
        except ConnectionError:
            consecutive_errors += 1
            print(f"🌐 Network error ({consecutive_errors}/{MAX_CONSECUTIVE_ERRORS})")
            speak("I'm having trouble connecting to the internet. Please check your connection...")
            time.sleep(2)

        # ____keyboard interrupt (CTRL + C) ________________
        except KeyboardInterrupt:
            speak("Shutting down, Goodbye!")
            display_shutdown()
            print("\n Interrupted by user.")
            break

        #____ Unexpected errors _______
        except Exception as e:
            consecutive_errors +=1
            print(f" Unexpected error ({consecutive_errors}/{MAX_CONSECUTIVE_ERRORS}: {e})")

            if consecutive_errors >= MAX_CONSECUTIVE_ERRORS:
                speak("I am experiencing repeated errors and need to restart. Goodbye.")
                display_shutdown()
                break

            speak("Something went wrong. Let me try again.")
            time.sleep(1)

if __name__ == "__main__":
    main()



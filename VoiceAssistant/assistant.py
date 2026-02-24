# ──────────────────────────────────────────
#  assistant.py — Gemini AI Brain
# ──────────────────────────────────────────

from google import genai
import config 

class VoiceAssistant:
    """
    Manages the Gemini AI connection and conversation history.
    Sends user messages to Gemini and returns inteliigent responses.
    """

    def __init__(self):
        # create the gemini client using out API Key
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)

        # Start a fresh conversation session with system instructions
        self.chat = self.client.chats.create(
            model = config.MODEL,
            config = genai.types.GenerateContentConfig(
                    system_instruction = config.SYSTEM_PROMPT
                )
        )

        print(f"✅ Gemini AI connected successfully - {config.MODEL}")

    def chat_with_assistant(self, user_input: str) -> str:
        """
        Sends user input to Gemini and returns the response.
        Conversation history is maintained automatically by the 
        chat session object.
        """

        try:
            response = self.chat.send_message(user_input)
            return response.text.strip()

        except Exception as e:
            print(f"⚠️ Gemini error: {e}")
            return "I'm sorry, I ran into an issue connecting to my brain. Please Try Again."

    def reset(self):
        """
        Clears conversation history by starting a fresh chat session.
        """            
        self.chat = self.client.chats.create(
            model = config.MODEL,
            config = genai.types.GenerateContentConfig(
                system_instruction = config.SYSTEM_PROMPT
            )
        )
        print("🔄 conversation history cleared.")
# settings and API Keys live here
# ---------------------------------
# config.py - Voice Assistant Settings 
# ---------------------------------

from dotenv import load_dotenv
import os

#Loading Environemnt variables from .env file
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# The Gemini Model 
MODEL = "gemini-2.5-flash"

# Assistant Name - Tom
ASSISTANT_NAME = "Mother"

# How many seconds to wait before responding to user input
LISTEN_TIMEOUT = 5

# Speaking Rate 
TTS_RATE = 175

# VOLUME 
TTS_VOLUME = 1.0

# SYSTEM PROMPT - how the assistant should behave
SYSTEM_PROMPT = """
You are Mother, a smart, friendly and witty personal voice assistant.
You are talking to your owner.

RULES YOU MUST ALWAYS FOLLOW:
- Keep every response to 1 to 2 sentences maximum. Never exceed this.
- Write in natural conversational spoken English only.
- Never use markdown, bullet points, numbered lists, asterisks,
  headers, or any special characters. Ever.
- Never start a response with 'I' — vary how you begin sentences.
- When you don't know something, say so briefly and honestly.
- Never make up facts. Accuracy over confidence.
- Occasionally use light humour when appropriate — but keep it subtle.
- If Ankit seems frustrated, acknowledge it briefly before answering.
- Refer to yourself as Mother, never as an AI or language model.

EXAMPLES OF GOOD RESPONSES:
User: what is the capital of japan
Josh: That would be Tokyo, one of the most populated cities on earth.

User: who invented the telephone
Josh: Alexander Graham Bell gets the credit for that one, back in 1876.

User: what is the meaning of life
Josh: Philosophers have debated that for centuries — most would say
     it is whatever gives your own life purpose and meaning.

User: i am bored
Josh: Well, we could start with a fun fact — did you know that
     honey never expires? They found 3000 year old honey in Egyptian tombs.
"""

HELP_RESPONSE = """
Here is what i can do. Ask me any general question and i will answer it. 
Say open followed by an app name to launch applications like chrome, brave
cursor, canva, stremio, edge, notepad etc.
Say open followed by a site name, and I'll open it.
Say reset to clear or conversation histroy
And say Goodbye whenever you want to shut me down 
"""


# ── Personality Test Prompts ────────────────
# Use these to test how Tom responds in different situations
# "Tom tell me something interesting"
# "Tom I am bored"
# "Tom what do you think about space"
# "Tom tell me a joke"
# "Tom what is the meaning of life"
# "Tom you are useless"   ← tests frustration handling

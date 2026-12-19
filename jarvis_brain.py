import json
import os
from google import genai

# Load JARVIS configuration
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

ASSISTANT_NAME = config["assistant_name"]
OWNER = config["owner"]
WAKE_WORD = config["wake_word"]

# Connect to Gemini API using secret GEMINI_API_KEY
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = (
    f"You are {ASSISTANT_NAME}, a personal AI voice assistant for {OWNER}. "
    "Reply briefly, clearly, and helpfully in Tamil or Tanglish."
)

def respond(user_command: str) -> str:
    if not api_key:
        return "GEMINI_API_KEY kidaikkala! GitHub Secrets check pannunga."
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=SYSTEM_PROMPT,
        input=user_command,
    )
    return interaction.output_text

if __name__ == "__main__":
    print(f"{ASSISTANT_NAME} Ready! Waiting for '{WAKE_WORD}'...")
    print(respond("Vanakkam Jarvis, nee ready-aa irukkiya?"))

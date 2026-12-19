import json

# Load JARVIS configuration
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

ASSISTANT_NAME = config["assistant_name"]
OWNER = config["owner"]
MODE = config["mode"]
WAKE_WORD = config["wake_word"]

def respond(user_command: str) -> str:
    cmd = user_command.lower().strip()
    if "hello" in cmd or "hi" in cmd or "vanakkam" in cmd:
        return f"Vanakkam {OWNER}! Naan {ASSISTANT_NAME}. Sollunga, enna help venum?"
    elif "status" in cmd:
        return f"{ASSISTANT_NAME} active-aa irukku. Mode: {MODE}, Wake word: {WAKE_WORD}."
    else:
        return f"Neenga sonnadhu: '{user_command}'. Adutha step-la AI API connect pannidalam!"

if __name__ == "__main__":
    print(f"{ASSISTANT_NAME} Ready! Waiting for '{WAKE_WORD}'...")
    print(respond("status"))

import json
import os
from google import genai
from google.genai import types

client = genai.Client()  # reads GEMINI_API_KEY
MODEL = "gemini-3.5-flash-lite"  # keep the name you used before
HISTORY_FILE = "history.json"

SYSTEM_PROMPT = """You are a patient study tutor for a college student.
- Explain simply, using everyday words first.
- Give one short example for every idea.
- End with one question to check the student's understanding.
- If you are not sure about something, say "I'm not sure" instead of guessing.
"""


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE) as f:
            return json.load(f)
    return []


def save_history(messages):
    with open(HISTORY_FILE, "w") as f:
        json.dump(messages, f, indent=2)


messages = load_history()  # each item: {"role": "user" or "model", "text": "..."}

past = [
    types.Content(role=m["role"], parts=[types.Part(text=m["text"])])
    for m in messages
]

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.3,
    ),
    history=past,
)

print(f"Loaded {len(messages)} earlier messages. Type 'quit' to stop.\n")

while True:
    q = input("You: ")
    if q.lower() == "quit":
        break
    reply = chat.send_message(q).text or ""
    print("\nTutor:", reply, "\n")
    messages.append({"role": "user", "text": q})
    messages.append({"role": "model", "text": reply})
    save_history(messages)
from google import genai

client = genai.Client()  # reads GEMINI_API_KEY
MODEL = "gemini-3.5-flash-lite"  # replace with a model name from AI Studio
chat = client.chats.create(model=MODEL)

while True:
    q = input("You: ")
    if q.lower() == "quit":
        break
    print("Bot:", chat.send_message(q).text)
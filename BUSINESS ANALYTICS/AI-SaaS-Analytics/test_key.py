import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")
print(f"Key: '{api_key}'")

if api_key:
    try:
        client = Groq(api_key=api_key)
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": "test"}],
            model="llama-3.1-8b-instant",
            max_tokens=10,
        )
        print("Success!")
    except Exception as e:
        print(f"Failed: {e}")
else:
    print("No key found")

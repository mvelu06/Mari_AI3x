import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

print("API Key:", os.getenv("GROQ_API_KEY")[:10] + "...")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": "Say Hello"
            }
        ]
    )

    print(response.choices[0].message.content)

except Exception as e:
    print(e)
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print("DEBUG API KEY:", api_key)

if not api_key:
    raise ValueError("❌ GROQ_API_KEY not found in .env")

client = Groq(api_key=api_key)

def query(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.9,      # ✅ adds randomness so questions vary each time
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        print("Groq API error:", e)
        raise RuntimeError(f"Groq API call failed: {str(e)}")

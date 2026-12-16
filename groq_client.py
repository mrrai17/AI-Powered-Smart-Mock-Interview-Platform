
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_response(prompt):
    """Send a prompt to Groq and return the AI response."""
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_completion_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as error:
        raise RuntimeError(f"Groq API error: {error}") from error

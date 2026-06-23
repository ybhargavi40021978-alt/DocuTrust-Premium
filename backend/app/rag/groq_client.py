"""
Groq API client for free, fast LLM access
"""
import os
from openai import OpenAI

def get_groq_client():
    """Initialize and return a Groq client"""
    return OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
        base_url=os.environ.get("OPENAI_BASE_URL", "https://api.groq.com/openai/v1")
    )

# Create a singleton client
groq_client = get_groq_client()
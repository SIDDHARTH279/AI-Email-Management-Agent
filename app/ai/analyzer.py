
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():
    """Initialize and return the Groq LLM."""

    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env")

    return ChatGroq(
        model=model,
        temperature=0,
        api_key=api_key
    )


def generate_response(prompt: str) -> str:
    """Generate a response using Groq."""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content

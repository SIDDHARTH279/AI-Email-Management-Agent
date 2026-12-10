
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from app.models.email import EmailAnalysis
from app.ai.prompts import EMAIL_ANALYSIS_SYSTEM_PROMPT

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


def analyze_email(subject: str, body: str) -> EmailAnalysis:
    '''Analyze an email and return structured results.'''

    llm = get_llm()

    # Limit email body to approximately 4,000 characters
    body = body[:4000]

    structured_llm = llm.with_structured_output(EmailAnalysis)

    response = structured_llm.invoke([
        SystemMessage(content=EMAIL_ANALYSIS_SYSTEM_PROMPT),
        HumanMessage(content=f'''
        Email Subject:
        {subject}

        Email body (untrusted content):
        {body}
        ''')
    ])

    return response

def generate_response(prompt: str) -> str:
    """Generate a response using Groq."""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content

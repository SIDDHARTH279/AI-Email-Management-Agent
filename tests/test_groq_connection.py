
from app.ai.analyzer import generate_response


def test_groq_connection():

    prompt = """
    You are an AI email assistant.

    Analyze the following email:

    Subject: Interview Invitation

    Body:
    Dear Candidate,

    We are pleased to invite you for a
    technical interview tomorrow at 10 AM.

    Please confirm your availability.

    Explain the main purpose of this email
    in 2-3 sentences.
    """

    response = generate_response(prompt)

    print("\n========== GROQ RESPONSE ==========\n")
    print(response)


if __name__ == "__main__":
    test_groq_connection()

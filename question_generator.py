
from groq_client import generate_response


def generate_questions(domain, role, experience, difficulty, number_of_questions=5):
    """
    Generate interview questions based on the selected domain,
    job role, experience level, and difficulty.
    """

    prompt = f"""
    You are an experienced technical and HR interviewer.

    Generate exactly {number_of_questions} interview questions.

    Domain: {domain}
    Job Role: {role}
    Experience Level: {experience}
    Difficulty: {difficulty}

    Requirements:
    1. Questions must be relevant to the selected job role.
    2. Match the selected experience level and difficulty.
    3. Include a mix of conceptual and practical questions where appropriate.
    4. Number the questions from 1 to {number_of_questions}.
    5. Do not provide answers or explanations.
    6. Avoid duplicate questions.

    Return only the numbered questions.
    """

    return generate_response(prompt)

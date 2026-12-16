
import json
import re

from groq_client import generate_response


def extract_json(response):
    """Extract valid JSON from an AI response."""

    response = response.strip()

    # Remove Markdown code fences if present
    response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response,
        flags=re.IGNORECASE
    ).strip()

    # First, try parsing the complete response
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        pass

    # Find a JSON object inside additional text
    start = response.find("{")
    end = response.rfind("}")

    if start == -1 or end == -1 or end <= start:
        raise ValueError("No valid JSON object found in AI response.")

    json_text = response[start:end + 1]

    try:
        return json.loads(json_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "The AI returned malformed JSON. Please try again."
        ) from error


def evaluate_answer(question, user_answer, domain, role):
    """Evaluate an interview answer and provide structured feedback."""

    if not user_answer or not user_answer.strip():
        return {
            "score": 0,
            "strengths": [],
            "improvements": ["No answer was submitted."],
            "feedback": "Please provide an answer to receive feedback.",
            "suggested_answer": "No suggested answer available."
        }

    prompt = f"""
You are an experienced technical interview evaluator.

Evaluate the candidate's answer based on:
1. Relevance
2. Conceptual understanding
3. Technical accuracy
4. Clarity
5. Completeness

Domain: {domain}
Job Role: {role}

Interview Question:
{question}

Candidate's Answer:
{user_answer}

Return ONLY one valid JSON object using exactly these keys:

{{
    "score": 7,
    "strengths": [
        "First strength",
        "Second strength"
    ],
    "improvements": [
        "First improvement",
        "Second improvement"
    ],
    "feedback": "Detailed personalized feedback.",
    "suggested_answer": "A better example answer."
}}

Important rules:
- Score must be a number between 0 and 10.
- Strengths must be a JSON array of strings.
- Improvements must be a JSON array of strings.
- Feedback must be a string.
- Suggested_answer must be a string.
- Evaluate only the submitted answer.
- Do not award a high score to an irrelevant answer.
- Do not include Markdown formatting.
- Do not include text before or after the JSON object.
- Ensure the JSON is syntactically valid.
"""

    # Try evaluation twice if the AI returns invalid JSON
    for attempt in range(2):

        try:
            response = generate_response(prompt)

            evaluation = extract_json(response)

            required_keys = [
                "score",
                "strengths",
                "improvements",
                "feedback",
                "suggested_answer"
            ]

            for key in required_keys:
                if key not in evaluation:
                    raise ValueError(
                        f"Missing evaluation field: {key}"
                    )

            score = float(evaluation["score"])

            if not 0 <= score <= 10:
                raise ValueError("Score must be between 0 and 10.")

            if not isinstance(evaluation["strengths"], list):
                raise ValueError("Strengths must be a list.")

            if not isinstance(evaluation["improvements"], list):
                raise ValueError("Improvements must be a list.")

            if not isinstance(evaluation["feedback"], str):
                raise ValueError("Feedback must be a string.")

            if not isinstance(evaluation["suggested_answer"], str):
                raise ValueError("Suggested answer must be a string.")

            evaluation["score"] = score

            return evaluation

        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as error:

            if attempt == 1:
                raise ValueError(
                    "Unable to generate a valid evaluation after "
                    "two attempts. Please try again."
                ) from error

    raise ValueError("Evaluation failed. Please try again.")

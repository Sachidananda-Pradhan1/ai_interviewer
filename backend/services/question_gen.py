from backend.services.hf_service import query
import random

# Interview question categories for variety
QUESTION_TYPES = [
    "a technical/conceptual question",
    "a problem-solving or scenario-based question",
    "a behavioral question (using STAR method)",
    "a question about past experience or projects",
    "a question about strengths, weaknesses, or self-assessment",
    "a situational question about how they'd handle a challenge",
]

def generate_question(role, resume_text="", asked_questions=None):
    # Pick a random question type for variety
    question_type = random.choice(QUESTION_TYPES)

    # Build context about already-asked questions
    avoid_section = ""
    if asked_questions:
        avoid_section = f"""
        Questions already asked (DO NOT repeat or ask anything similar):
        {chr(10).join(f'- {q}' for q in asked_questions)}
        """

    if resume_text.strip():
        prompt = f"""
        You are a professional interviewer conducting a job interview.

        Candidate's resume summary:
        {resume_text[:1500]}

        Job role: {role}

        Ask {question_type} tailored to the candidate's background and this role.
        {avoid_section}
        Output ONLY the question itself. No preamble, no explanation, no numbering.
        """
    else:
        prompt = f"""
        You are a professional interviewer conducting a job interview.

        Job role: {role}

        Ask {question_type} relevant to this role.
        {avoid_section}
        Output ONLY the question itself. No preamble, no explanation, no numbering.
        """

    return query(prompt)

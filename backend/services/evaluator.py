from backend.services.hf_service import query

def evaluate_answer(question, answer):
    if not answer or not answer.strip():
        return {"feedback": "No answer was provided. Please type or speak your answer before submitting."}

    prompt = f"""You are a strict but fair professional interviewer evaluating a candidate's answer.

Interview Question:
{question}

Candidate's Answer:
{answer}

Evaluate the answer thoroughly using these criteria:
1. Relevance — Does the answer actually address the question asked?
2. Depth — Is there enough detail, explanation, or examples?
3. Clarity — Is it well-structured and easy to understand?
4. Correctness — Is the content technically or factually accurate?

Respond in this EXACT format:

Score: X/10

Strengths:
- [specific strength 1]
- [specific strength 2]

Weaknesses:
- [specific weakness 1]
- [specific weakness 2]

Suggestion:
[One concrete tip to improve this answer]

Be specific and refer directly to what the candidate said. Do not be vague or generic.
"""

    result = query(prompt)
    return {"feedback": result}

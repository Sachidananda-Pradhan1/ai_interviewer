from flask import Blueprint, request, jsonify
from backend.services.question_gen import generate_question
from backend.services.evaluator import evaluate_answer
from backend.services.resume_parser import extract_text

interview_bp = Blueprint('interview', __name__)

@interview_bp.route("/question", methods=["POST"])
def get_question():
    resume_text = ""
    asked_questions = []

    # FormData request (with optional resume upload)
    if request.content_type and "multipart/form-data" in request.content_type:
        role = request.form.get("role", "Data Scientist")
        if "resume" in request.files:
            file = request.files["resume"]
            if file and file.filename.endswith(".pdf"):
                try:
                    resume_text = extract_text(file)
                except Exception as e:
                    print("Resume parse error:", e)
    else:
        # JSON request
        data = request.get_json(silent=True) or {}
        role = data.get("role", "Data Scientist")
        asked_questions = data.get("asked_questions", [])  # ✅ receive history

    try:
        question = generate_question(role, resume_text, asked_questions)
        print("QUESTION:", question)
        return jsonify({"question": question})
    except Exception as e:
        print("Question generation error:", e)
        return jsonify({"error": str(e)}), 500


@interview_bp.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    question = data.get("question")
    answer = data.get("answer")

    try:
        result = evaluate_answer(question, answer)
        return jsonify(result)
    except Exception as e:
        print("Evaluation error:", e)
        return jsonify({"feedback": f"Error evaluating answer: {str(e)}"}), 500

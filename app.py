from flask import Flask, send_from_directory, session, redirect
from flask_cors import CORS
from backend.routes.interview import interview_bp
from backend.routes.auth import auth_bp, init_db
import os

app = Flask(__name__, static_folder="frontend")
CORS(app, supports_credentials=True)

app.secret_key = os.environ.get("SECRET_KEY", "ai-interviewer-secret-key-2024")

# Register blueprints
app.register_blueprint(interview_bp, url_prefix="/api")
app.register_blueprint(auth_bp, url_prefix="/api/auth")

# Initialize DB on startup
with app.app_context():
    init_db()

# ── Frontend routes ──────────────────────────────────────────────────────────

@app.route("/")
def home():
    if 'user_id' in session:
        return send_from_directory("frontend", "index.html")
    return send_from_directory("frontend", "login.html")

@app.route("/login.html")
def login_page():
    return send_from_directory("frontend", "login.html")

@app.route("/index.html")
def index_page():
    if 'user_id' not in session:
        return redirect("/login.html")
    return send_from_directory("frontend", "index.html")

@app.route("/interview.html")
def interview_page():
    if 'user_id' not in session:
        return redirect("/login.html")
    return send_from_directory("frontend", "interview.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory("frontend", path)

# ── Run ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
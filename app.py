"""
app.py — Flask REST API for the Disha AI Career Counselor.
Exposes endpoints consumed by the frontend.
"""

from __future__ import annotations

import logging
import os
import sys
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from config import cfg
from agent.career_agent import CareerAgent

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)

# ── App init ──────────────────────────────────────────────────────────────────
# Serve frontend/index.html from the parent directory
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app, origins="*")

agent = CareerAgent()

# ── Serve frontend ────────────────────────────────────────────────────────────
@app.route("/")
def index():
    """Serve the frontend single-page app."""
    return send_from_directory(FRONTEND_DIR, "index.html")


# ── Health check ──────────────────────────────────────────────────────────────
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model": cfg.GRANITE_MODEL_ID})


# ── Chat endpoint ─────────────────────────────────────────────────────────────
@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Request body:
        {
            "message": "I want to become a software developer",
            "profile": {
                "name": "Ravi",
                "age": 19,
                "state": "Uttar Pradesh",
                "qualification": "12th pass",
                "interests": ["computers", "gaming"]
            },
            "history": [
                {"role": "user",      "content": "..."},
                {"role": "assistant", "content": "..."}
            ]
        }
    """
    data = request.get_json(force=True)
    if not data or not data.get("message"):
        return jsonify({"error": "Missing 'message' in request body"}), 400

    user_message   = str(data["message"]).strip()
    user_profile   = data.get("profile", {})
    history        = data.get("history", [])

    try:
        result = agent.chat(
            user_message=user_message,
            user_profile=user_profile,
            conversation_history=history,
        )
        return jsonify(result)
    except RuntimeError as exc:
        logger.error("Chat error: %s", exc)
        return jsonify({"error": str(exc)}), 502


# ── Assessment questions ───────────────────────────────────────────────────────
@app.route("/api/assessment/questions", methods=["GET"])
def assessment_questions():
    """Return the list of interest assessment questions."""
    return jsonify({"questions": agent.get_assessment_questions()})


# ── Assessment submit ──────────────────────────────────────────────────────────
@app.route("/api/assessment/submit", methods=["POST"])
def assessment_submit():
    """
    Request body:
        {
            "answers": {"q1": "A", "q2": "C", "q3": "B", "q4": "D"},
            "profile": { ... same as chat ... }
        }
    """
    data = request.get_json(force=True)
    if not data or not data.get("answers"):
        return jsonify({"error": "Missing 'answers' in request body"}), 400

    answers      = data["answers"]
    user_profile = data.get("profile", {})

    try:
        result = agent.assess_and_recommend(answers=answers, user_profile=user_profile)
        return jsonify(result)
    except RuntimeError as exc:
        logger.error("Assessment error: %s", exc)
        return jsonify({"error": str(exc)}), 502


# ── Scheme search ──────────────────────────────────────────────────────────────
@app.route("/api/schemes", methods=["GET"])
def schemes():
    """
    Query param: q=<search term>
    Returns matching government schemes.
    """
    from data.government_schemes import search_schemes
    query = request.args.get("q", "skill training")
    return jsonify({"schemes": search_schemes(query)})


# ── Course recommendations ─────────────────────────────────────────────────────
@app.route("/api/courses", methods=["GET"])
def courses():
    """
    Query params: interests=IT,healthcare  goal=software developer
    Returns recommended courses.
    """
    from data.online_courses import recommend_courses
    raw_interests = request.args.get("interests", "")
    interests = [i.strip() for i in raw_interests.split(",") if i.strip()]
    goal = request.args.get("goal", "")
    return jsonify({"courses": recommend_courses(interests, goal)})


# ── Career paths ───────────────────────────────────────────────────────────────
@app.route("/api/careers", methods=["GET"])
def careers():
    """
    Query param: field=<field name>
    Returns career paths for a given field.
    """
    from data.career_paths import get_career_by_field, CAREER_PATHS
    field = request.args.get("field", "")
    result = get_career_by_field(field) if field else CAREER_PATHS
    return jsonify({"careers": result})


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    try:
        cfg.validate()
    except ValueError as e:
        logger.warning("Config warning: %s", e)

    app.run(
        host="0.0.0.0",
        port=cfg.FLASK_PORT,
        debug=(cfg.FLASK_ENV == "development"),
    )

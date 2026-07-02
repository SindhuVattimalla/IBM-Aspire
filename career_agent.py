"""
agent/career_agent.py
Core AI agent orchestrator — receives user input, retrieves relevant context
from the knowledge base, builds a Granite prompt, and returns a response.
"""

from __future__ import annotations

import logging
from typing import Optional

from ibm_client import generate
from agent.prompts import build_career_guidance_prompt, build_assessment_summary_prompt
from data.government_schemes import search_schemes
from data.online_courses import recommend_courses
from data.career_paths import get_career_by_field, CAREER_PATHS
from tools.interest_assessment import score_answers, get_questions

logger = logging.getLogger(__name__)


class CareerAgent:
    """
    Stateless agent that orchestrates context retrieval and Granite inference.
    Session state (conversation history, user profile) is passed in per request.
    """

    # ── Public API ────────────────────────────────────────────────────────────

    def chat(
        self,
        user_message: str,
        user_profile: dict,
        conversation_history: Optional[list[dict]] = None,
    ) -> dict:
        """
        Handle a free-form chat message.

        Returns:
            {
                "response":  str,        # Granite's reply
                "schemes":   list[dict], # relevant schemes shown
                "courses":   list[dict], # relevant courses shown
            }
        """
        conversation_history = conversation_history or []

        # ── 1. Retrieve context ───────────────────────────────────────────────
        interests = user_profile.get("interests", [])
        if isinstance(interests, str):
            interests = [interests]

        # Merge user message keywords with declared interests for retrieval
        retrieval_text = user_message + " " + " ".join(interests)

        schemes   = search_schemes(retrieval_text)
        courses   = recommend_courses(interests, career_goal=user_message)
        careers   = self._relevant_careers(retrieval_text)

        # ── 2. Serialise context to text ──────────────────────────────────────
        schemes_text  = self._serialise_schemes(schemes[:3])
        courses_text  = self._serialise_courses(courses[:3])
        careers_text  = self._serialise_careers(careers[:2])

        # ── 3. Build prompt & call Granite ────────────────────────────────────
        prompt = build_career_guidance_prompt(
            user_message=user_message,
            user_profile=user_profile,
            career_context=careers_text,
            schemes_context=schemes_text,
            courses_context=courses_text,
            conversation_history=conversation_history,
        )

        response_text = generate(prompt)

        return {
            "response": response_text,
            "schemes":  schemes[:3],
            "courses":  courses[:3],
        }

    def assess_and_recommend(
        self,
        answers: dict[str, str],
        user_profile: dict,
    ) -> dict:
        """
        Score the interest assessment answers and return a personalised summary.

        Returns:
            {
                "top_fields":  list[str],
                "careers":     list[dict],
                "schemes":     list[dict],
                "courses":     list[dict],
                "summary":     str,       # Granite-generated narrative
            }
        """
        top_fields = score_answers(answers)

        # Aggregate context for top 2 fields
        careers: list[dict] = []
        schemes: list[dict] = []
        courses: list[dict] = []
        seen_scheme_names: set[str] = set()
        seen_course_titles: set[str] = set()

        for field in top_fields[:2]:
            careers.extend(get_career_by_field(field))
            for s in search_schemes(field):
                if s["name"] not in seen_scheme_names:
                    schemes.append(s)
                    seen_scheme_names.add(s["name"])
            for c in recommend_courses([field]):
                if c["title"] not in seen_course_titles:
                    courses.append(c)
                    seen_course_titles.add(c["title"])

        # Build Granite summary
        prompt = build_assessment_summary_prompt(answers, top_fields, user_profile)
        summary = generate(prompt)

        return {
            "top_fields": top_fields[:3],
            "careers":    careers[:4],
            "schemes":    schemes[:4],
            "courses":    courses[:4],
            "summary":    summary,
        }

    def get_assessment_questions(self) -> list[dict]:
        return get_questions()

    # ── Private helpers ───────────────────────────────────────────────────────

    def _relevant_careers(self, text: str) -> list[dict]:
        text_lower = text.lower()
        results = [
            c for c in CAREER_PATHS
            if any(
                kw in text_lower
                for kw in c["field"].lower().split()
                + [r.lower() for r in c["roles"]]
            )
        ]
        return results or CAREER_PATHS[:2]

    @staticmethod
    def _serialise_schemes(schemes: list[dict]) -> str:
        if not schemes:
            return ""
        lines = []
        for s in schemes:
            lines.append(
                f"• {s['name']}: {s['description'][:150]}... "
                f"Eligibility: {s['eligibility']}. Apply: {s['how_to_apply']}"
            )
        return "\n".join(lines)

    @staticmethod
    def _serialise_courses(courses: list[dict]) -> str:
        if not courses:
            return ""
        lines = []
        for c in courses:
            lines.append(
                f"• {c['title']} ({c['platform']}) — {c['cost']}, {c['duration']}. "
                f"Skills: {', '.join(c['skills'][:3])}. URL: {c['url']}"
            )
        return "\n".join(lines)

    @staticmethod
    def _serialise_careers(careers: list[dict]) -> str:
        if not careers:
            return ""
        lines = []
        for c in careers:
            roles = ", ".join(c["roles"][:3])
            lines.append(
                f"• {c['field']}: Roles — {roles}. "
                f"Starting salary: {c['avg_starting_salary']}. "
                f"Time to entry: {c['time_to_entry']}."
            )
        return "\n".join(lines)

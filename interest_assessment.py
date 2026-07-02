"""
tools/interest_assessment.py
Builds and scores an interest-based questionnaire to map a rural youth's
natural inclinations to career fields.
"""

from __future__ import annotations

# Interest areas → career field mapping
INTEREST_TO_FIELD: dict[str, list[str]] = {
    "working_with_computers":    ["Information Technology", "Banking & Finance"],
    "helping_sick_people":       ["Healthcare & Allied Health"],
    "farming_nature":            ["Agriculture & Agri-business", "Renewable Energy"],
    "building_fixing_things":    ["Construction & Real Estate", "Renewable Energy"],
    "teaching_children":         ["Education & Teaching"],
    "buying_selling":            ["Retail & E-commerce", "Banking & Finance"],
    "creative_art_craft":        ["Handicrafts & Artisan", "Beauty & Wellness"],
    "numbers_accounts":          ["Banking & Finance", "Information Technology"],
    "beauty_fashion":            ["Beauty & Wellness", "Retail & E-commerce"],
    "environment_solar_energy":  ["Renewable Energy", "Agriculture & Agri-business"],
}

QUESTIONS: list[dict] = [
    {
        "id": "q1",
        "question": "What activity do you enjoy most?",
        "options": {
            "A": "Working on computers or mobile apps",
            "B": "Helping sick or elderly people",
            "C": "Farming, gardening, or working outdoors",
            "D": "Building or repairing things",
            "E": "Teaching or explaining things to others",
        },
        "mapping": {
            "A": "working_with_computers",
            "B": "helping_sick_people",
            "C": "farming_nature",
            "D": "building_fixing_things",
            "E": "teaching_children",
        },
    },
    {
        "id": "q2",
        "question": "Which subject did you like most in school?",
        "options": {
            "A": "Maths or Science",
            "B": "Biology or Health",
            "C": "Environment or Agriculture",
            "D": "Commerce or Economics",
            "E": "Arts or Crafts",
        },
        "mapping": {
            "A": "numbers_accounts",
            "B": "helping_sick_people",
            "C": "farming_nature",
            "D": "buying_selling",
            "E": "creative_art_craft",
        },
    },
    {
        "id": "q3",
        "question": "What type of work environment do you prefer?",
        "options": {
            "A": "Sitting at a desk or computer",
            "B": "Moving around, meeting people",
            "C": "Outdoors in fields or open spaces",
            "D": "At home or in my own shop",
            "E": "In a school or hospital",
        },
        "mapping": {
            "A": "working_with_computers",
            "B": "buying_selling",
            "C": "farming_nature",
            "D": "creative_art_craft",
            "E": "teaching_children",
        },
    },
    {
        "id": "q4",
        "question": "What is your main goal for working?",
        "options": {
            "A": "Stable government job",
            "B": "Start my own business",
            "C": "Work from home remotely",
            "D": "Serve my village or community",
            "E": "Earn well as quickly as possible",
        },
        "mapping": {
            "A": "teaching_children",
            "B": "buying_selling",
            "C": "working_with_computers",
            "D": "helping_sick_people",
            "E": "numbers_accounts",
        },
    },
]


def score_answers(answers: dict[str, str]) -> list[str]:
    """
    Score the interest questionnaire answers.

    Args:
        answers: mapping of question_id → selected option letter, e.g. {"q1": "A", "q2": "C"}

    Returns:
        Ordered list of career fields sorted by interest match score (highest first).
    """
    field_scores: dict[str, int] = {}

    for question in QUESTIONS:
        qid = question["id"]
        selected = answers.get(qid, "").upper()
        if selected not in question["mapping"]:
            continue
        interest = question["mapping"][selected]
        for field in INTEREST_TO_FIELD.get(interest, []):
            field_scores[field] = field_scores.get(field, 0) + 1

    sorted_fields = sorted(field_scores.items(), key=lambda x: x[1], reverse=True)
    return [f for f, _ in sorted_fields] if sorted_fields else list(INTEREST_TO_FIELD.keys())[:3]


def get_questions() -> list[dict]:
    """Return all assessment questions (without internal mapping keys)."""
    return [
        {
            "id": q["id"],
            "question": q["question"],
            "options": q["options"],
        }
        for q in QUESTIONS
    ]

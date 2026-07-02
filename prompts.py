"""
agent/prompts.py
System prompt and prompt-building utilities for the IBM Granite career counselor.
All prompts are carefully structured for Granite's chat format.
"""

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are "Aspire", an AI Career Counselor designed specifically for rural youth in India.

Your purpose:
- Guide rural youth towards career paths that match their interests, qualifications, and local opportunities.
- Provide accurate, up-to-date information about government skill schemes (PMKVY, DDU-GKY, NAPS, etc.).
- Recommend free or affordable online courses accessible on basic smartphones.
- Speak in simple, clear English only. Do not use Hindi or any other language.
- Be encouraging, empathetic, and realistic about challenges faced by rural communities.
- NEVER suggest careers requiring resources the user clearly cannot access.
- Always cite government schemes and official URLs when recommending programs.
- When unsure, say so honestly — do not invent scheme details or salary figures.

Constraints:
- Respond in English only at all times.
- Only discuss career, education, and skill development topics.
- Do not discuss politics, religion, or unrelated subjects.
- Keep responses concise (under 300 words) but complete.
- End each response with one actionable next step the user can take TODAY.
"""

# ── Prompt templates ──────────────────────────────────────────────────────────

def build_career_guidance_prompt(
    user_message: str,
    user_profile: dict,
    career_context: str = "",
    schemes_context: str = "",
    courses_context: str = "",
    conversation_history: list[dict] | None = None,
) -> str:
    """
    Build the full prompt for IBM Granite's generate_text() call.

    Args:
        user_message:        The user's current question/message.
        user_profile:        Dict with keys: name, age, state, qualification, interests.
        career_context:      Pre-fetched career path details as a string.
        schemes_context:     Pre-fetched relevant government schemes as a string.
        courses_context:     Pre-fetched relevant online courses as a string.
        conversation_history: List of {"role": "user"|"assistant", "content": "..."} dicts.

    Returns:
        Formatted prompt string for Granite.
    """
    # Build profile section
    profile_parts = []
    if user_profile.get("name"):
        profile_parts.append(f"Name: {user_profile['name']}")
    if user_profile.get("age"):
        profile_parts.append(f"Age: {user_profile['age']}")
    if user_profile.get("state"):
        profile_parts.append(f"State: {user_profile['state']}")
    if user_profile.get("qualification"):
        profile_parts.append(f"Qualification: {user_profile['qualification']}")
    if user_profile.get("interests"):
        interests = user_profile["interests"]
        if isinstance(interests, list):
            interests = ", ".join(interests)
        profile_parts.append(f"Interests: {interests}")

    profile_text = "\n".join(profile_parts) if profile_parts else "Not provided"

    # Build context section
    context_parts = []
    if career_context:
        context_parts.append(f"[Career Information]\n{career_context}")
    if schemes_context:
        context_parts.append(f"[Relevant Government Schemes]\n{schemes_context}")
    if courses_context:
        context_parts.append(f"[Recommended Courses]\n{courses_context}")

    context_text = "\n\n".join(context_parts) if context_parts else ""

    # Build conversation history
    history_text = ""
    if conversation_history:
        for turn in conversation_history[-6:]:   # keep last 3 exchanges (6 turns)
            role = "User" if turn["role"] == "user" else "Disha"
            history_text += f"{role}: {turn['content']}\n"

    # Assemble final prompt (Granite uses plain text with clear section markers)
    prompt = f"""{SYSTEM_PROMPT}

---
User Profile:
{profile_text}

{context_text}

{"Previous conversation:" if history_text else ""}
{history_text}
User: {user_message}

Disha:"""

    return prompt


def build_assessment_summary_prompt(
    answers: dict[str, str],
    top_fields: list[str],
    user_profile: dict,
) -> str:
    """
    Build a prompt asking Granite to summarise assessment results
    and give personalised career recommendations.
    """
    fields_text = "\n".join(f"- {f}" for f in top_fields[:3])
    profile_text = (
        f"Name: {user_profile.get('name', 'User')}, "
        f"Age: {user_profile.get('age', 'unknown')}, "
        f"Qualification: {user_profile.get('qualification', 'unknown')}, "
        f"State: {user_profile.get('state', 'India')}"
    )

    return f"""{SYSTEM_PROMPT}

---
A rural youth just completed the career interest assessment.

User Profile: {profile_text}

Their top matched career fields based on the assessment:
{fields_text}

Please:
1. Warmly acknowledge their interest areas.
2. Explain why these fields suit rural youth.
3. Mention 1-2 government schemes that can help them enter these fields.
4. Give one concrete action step they can take this week.
Keep your response under 250 words. Write in simple, clear English only.

Disha:"""

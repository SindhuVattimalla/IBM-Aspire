"""
data/online_courses.py
Curated list of FREE / low-cost online courses accessible to rural youth
(mobile-friendly, available in Indian languages where possible).
"""

COURSES: list[dict] = [
    # ── IT & Digital ──────────────────────────────────────────────────────────
    {
        "title": "Google IT Support Certificate",
        "platform": "Coursera (Google)",
        "url": "https://www.coursera.org/professional-certificates/google-it-support",
        "cost": "Free to audit / ₹1,800/month for certificate",
        "duration": "6 months (5 hrs/week)",
        "skills": ["IT support", "networking", "troubleshooting", "cybersecurity basics"],
        "career_paths": ["IT Technician", "Help Desk", "Network Support"],
        "language": "English",
        "mobile_friendly": True,
    },
    {
        "title": "Python for Everybody",
        "platform": "Coursera (University of Michigan)",
        "url": "https://www.coursera.org/specializations/python",
        "cost": "Free to audit",
        "duration": "8 months (3 hrs/week)",
        "skills": ["Python programming", "data structures", "web scraping", "databases"],
        "career_paths": ["Software Developer", "Data Analyst", "Automation Engineer"],
        "language": "English",
        "mobile_friendly": True,
    },
    {
        "title": "Digital Marketing Fundamentals",
        "platform": "Google Digital Garage",
        "url": "https://learndigital.withgoogle.com/digitalgarage",
        "cost": "Free with certificate",
        "duration": "40 hours",
        "skills": ["SEO", "social media", "email marketing", "analytics"],
        "career_paths": ["Digital Marketer", "Social Media Manager", "E-commerce Executive"],
        "language": "English, Hindi",
        "mobile_friendly": True,
    },
    {
        "title": "Tally Prime – Accounting & GST",
        "platform": "TallyAcademy",
        "url": "https://tallysolutions.com/tally-academy/",
        "cost": "Free basics / paid advanced",
        "duration": "2-3 months",
        "skills": ["Accounting", "GST filing", "inventory management", "payroll"],
        "career_paths": ["Accountant", "GST Practitioner", "Office Assistant"],
        "language": "Hindi, English, and regional languages",
        "mobile_friendly": False,
    },
    # ── Healthcare ────────────────────────────────────────────────────────────
    {
        "title": "Community Health Worker Training",
        "platform": "NIHFW / NHM",
        "url": "https://nihfw.ac.in",
        "cost": "Free",
        "duration": "3-6 months",
        "skills": ["Basic health assessment", "maternal care", "first aid", "nutrition"],
        "career_paths": ["ASHA Worker", "ANM", "Health Worker"],
        "language": "Hindi and regional languages",
        "mobile_friendly": True,
    },
    # ── Agriculture & Environment ─────────────────────────────────────────────
    {
        "title": "Sustainable Agriculture & Food Systems",
        "platform": "SWAYAM (ICAR)",
        "url": "https://swayam.gov.in",
        "cost": "Free",
        "duration": "12 weeks",
        "skills": ["Organic farming", "soil health", "irrigation", "post-harvest"],
        "career_paths": ["Progressive Farmer", "Agri-entrepreneur", "Extension Worker"],
        "language": "Hindi, English",
        "mobile_friendly": True,
    },
    # ── Finance & Entrepreneurship ────────────────────────────────────────────
    {
        "title": "Financial Literacy & Banking Basics",
        "platform": "PMJDY / RBI Kehta Hai",
        "url": "https://www.rbi.org.in/financialeducation/",
        "cost": "Free",
        "duration": "Self-paced",
        "skills": ["Banking", "savings", "insurance", "loans", "digital payments"],
        "career_paths": ["Bank Mitras", "CSC Operator", "Self-employed"],
        "language": "Hindi, English, and 12 regional languages",
        "mobile_friendly": True,
    },
    {
        "title": "Entrepreneurship Development Program",
        "platform": "NIESBUD",
        "url": "https://www.niesbud.nic.in",
        "cost": "Subsidised (₹500-2000)",
        "duration": "2-4 weeks",
        "skills": ["Business planning", "marketing", "finance", "legal basics"],
        "career_paths": ["Entrepreneur", "Small Business Owner", "Social Entrepreneur"],
        "language": "Hindi, English",
        "mobile_friendly": False,
    },
    # ── Vocational ────────────────────────────────────────────────────────────
    {
        "title": "Beauty & Wellness Certificate",
        "platform": "NSDC / Skill India",
        "url": "https://skillindiadigital.gov.in",
        "cost": "Free (PMKVY funded)",
        "duration": "3-6 months",
        "skills": ["Hair care", "skin care", "makeup", "salon management"],
        "career_paths": ["Beautician", "Salon Owner", "Spa Therapist"],
        "language": "Hindi and regional languages",
        "mobile_friendly": True,
    },
    {
        "title": "Electrical Wiring & Solar Installation",
        "platform": "ITI / NSDC",
        "url": "https://www.dgt.gov.in",
        "cost": "Free / subsidised at ITI",
        "duration": "6 months",
        "skills": ["Electrical safety", "wiring", "solar panel setup", "maintenance"],
        "career_paths": ["Electrician", "Solar Technician", "Self-employed Contractor"],
        "language": "Hindi and regional languages",
        "mobile_friendly": False,
    },
]


def recommend_courses(interests: list[str], career_goal: str = "") -> list[dict]:
    """
    Return courses matching any of the given interests or career goal keywords.
    """
    keywords = [kw.lower() for kw in interests]
    if career_goal:
        keywords += career_goal.lower().split()

    results = []
    seen = set()
    for course in COURSES:
        text = (
            course["title"] + " " +
            " ".join(course["skills"]) + " " +
            " ".join(course["career_paths"])
        ).lower()
        if any(kw in text for kw in keywords) and course["title"] not in seen:
            results.append(course)
            seen.add(course["title"])

    return results[:5] if results else COURSES[:3]

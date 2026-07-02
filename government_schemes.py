"""
data/government_schemes.py
Static, curated knowledge base of Indian government skill & career schemes.
Each scheme has a structured entry so the agent can cite accurate information.
"""

SCHEMES: list[dict] = [
    {
        "name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY)",
        "ministry": "Ministry of Skill Development & Entrepreneurship",
        "description": (
            "India's flagship skill-certification scheme offering short-term training "
            "in 300+ job roles across sectors like IT, construction, healthcare, retail, "
            "beauty, logistics, and agriculture. Training is FREE and candidates earn a "
            "government-recognised certificate plus cash reward on completion."
        ),
        "eligibility": "Youth aged 15-45 years; school dropouts and graduates both eligible.",
        "how_to_apply": "Visit the nearest PMKVY Training Centre or register at https://www.pmkvyofficial.org",
        "sectors": ["IT", "Healthcare", "Agriculture", "Construction", "Retail", "Beauty", "Logistics"],
        "duration": "150-300 hours (varies by trade)",
        "cost": "Free (government-funded)",
    },
    {
        "name": "National Apprenticeship Promotion Scheme (NAPS)",
        "ministry": "Ministry of Skill Development & Entrepreneurship",
        "description": (
            "Connects youth with employers for on-the-job apprenticeship training. "
            "Government reimburses 25% of the stipend (up to ₹1,500/month) paid by employers. "
            "Builds real-world experience while earning a stipend."
        ),
        "eligibility": "ITI/diploma holders and graduates aged 14-35 years.",
        "how_to_apply": "Register at https://www.apprenticeshipindia.gov.in",
        "sectors": ["Manufacturing", "IT", "Healthcare", "Hospitality", "Automobile"],
        "duration": "6 months to 3 years",
        "cost": "Free; stipend provided",
    },
    {
        "name": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana (DDU-GKY)",
        "ministry": "Ministry of Rural Development",
        "description": (
            "Exclusively targets rural youth from poor families. Provides placement-linked "
            "skill training with assured placement (minimum 70% placement guarantee). "
            "Covers accommodation, food, training, and transport costs."
        ),
        "eligibility": "Rural youth aged 15-35 from poor households (SECC data). SC/ST: up to 45 years.",
        "how_to_apply": "Contact Block Development Office (BDO) or visit https://ddugky.gov.in",
        "sectors": ["IT/ITeS", "Construction", "Retail", "Healthcare", "Hospitality", "Apparel"],
        "duration": "3 months to 1 year",
        "cost": "Completely free including food & lodging",
    },
    {
        "name": "Skill India Digital Hub (SIDH)",
        "ministry": "Ministry of Skill Development & Entrepreneurship",
        "description": (
            "Free online skill-development platform with 500+ courses in technical, "
            "digital, and soft-skills. Courses available in multiple Indian languages. "
            "Mobile-friendly — accessible on basic smartphones."
        ),
        "eligibility": "Open to all Indian citizens.",
        "how_to_apply": "Register free at https://skillindiadigital.gov.in",
        "sectors": ["Digital Skills", "Finance", "Agriculture", "Coding", "Entrepreneurship"],
        "duration": "Self-paced",
        "cost": "Free",
    },
    {
        "name": "PM SVANidhi (Street Vendor AtmaNirbhar Nidhi)",
        "ministry": "Ministry of Housing & Urban Affairs",
        "description": (
            "Micro-credit scheme for street vendors and small rural entrepreneurs. "
            "Collateral-free loans of ₹10,000 (1st loan), ₹20,000 (2nd), ₹50,000 (3rd). "
            "Interest subsidy of 7% on timely repayment. Helps youth start micro-businesses."
        ),
        "eligibility": "Street vendors and small traders; rural entrepreneurs.",
        "how_to_apply": "Apply via https://pmsvanidhi.mohua.gov.in or nearest bank/CSC.",
        "sectors": ["Entrepreneurship", "Retail", "Food & Beverages", "Handicrafts"],
        "duration": "Loan term: 1 year",
        "cost": "Loan (low interest with subsidy)",
    },
    {
        "name": "Agri Clinics and Agri Business Centres (ACABC)",
        "ministry": "Ministry of Agriculture & Farmers Welfare",
        "description": (
            "Free 2-month training for agriculture graduates to set up agri-clinics or "
            "agri-business centres. Government provides ₹20 lakh loan for SC/ST/Women and "
            "₹10 lakh for others to start their own agri-enterprise."
        ),
        "eligibility": "Agriculture graduates / diploma holders.",
        "how_to_apply": "Contact MANAGE: https://www.manage.gov.in",
        "sectors": ["Agriculture", "Agri-business", "Horticulture", "Fisheries"],
        "duration": "2 months training",
        "cost": "Free training + subsidised startup loan",
    },
    {
        "name": "National Rural Livelihood Mission (NRLM) – Aajeevika",
        "ministry": "Ministry of Rural Development",
        "description": (
            "Creates Self-Help Groups (SHGs) for rural women and provides skill training, "
            "linkage to credit, and market access. Members get interest subvention on loans "
            "and training in livelihood skills."
        ),
        "eligibility": "Rural households below poverty line; focus on women.",
        "how_to_apply": "Contact nearest SHG / Block Development Office.",
        "sectors": ["Agriculture", "Handicrafts", "Animal Husbandry", "Micro-enterprise"],
        "duration": "Ongoing",
        "cost": "Free",
    },
    {
        "name": "eShram Portal",
        "ministry": "Ministry of Labour & Employment",
        "description": (
            "National database and registration portal for unorganised workers. "
            "Registered workers get UAN (Universal Account Number), ₹2 lakh accident "
            "insurance, and priority access to social-security schemes."
        ),
        "eligibility": "Unorganised sector workers aged 16-59.",
        "how_to_apply": "Self-register at https://eshram.gov.in or nearest CSC.",
        "sectors": ["All unorganised sectors"],
        "duration": "One-time registration",
        "cost": "Free",
    },
]


def search_schemes(query: str) -> list[dict]:
    """
    Simple keyword-based scheme search.
    Returns schemes where query words match name, description, or sectors.
    """
    query_words = query.lower().split()
    results = []
    for scheme in SCHEMES:
        text = (
            scheme["name"] + " " +
            scheme["description"] + " " +
            " ".join(scheme["sectors"])
        ).lower()
        if any(word in text for word in query_words):
            results.append(scheme)
    return results or SCHEMES[:3]   # fall back to top 3 if nothing matched

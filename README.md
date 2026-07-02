# 🌱 Disha — AI Career Counselor for Rural Youth

**"दिशा" (Disha) means Direction in Hindi.**

An AI-powered career guidance platform built for rural youth in India who lack access to structured career counseling. Powered by **IBM Granite** (via **IBM Cloud Lite / watsonx.ai**) and accessible on basic smartphones.

---

## 🎯 Problem Statement

Rural youth in India face:
- **No access** to professional career counselors
- **Unawareness** of government skill schemes (PMKVY, DDU-GKY, NAPS, etc.)
- **Skill mismatch** leading to underemployment
- **Language barriers** — guidance available only in English
- **Connectivity challenges** — limited data, basic smartphones

## 💡 Solution: Disha AI

| Feature | Description |
|---------|-------------|
| 🤖 **AI Chat (IBM Granite)** | Conversational career counselor powered by IBM Granite 3.1 8B on watsonx.ai |
| 📋 **Interest Assessment** | 4-question bilingual quiz mapping interests to career fields |
| 🏛️ **Government Schemes** | Curated database of 8 schemes (PMKVY, DDU-GKY, NAPS, eShram, etc.) |
| 📚 **Free Courses** | 10 free/low-cost courses accessible on mobile |
| 💼 **Career Paths** | 10 career paths with salary ranges, entry requirements, rural relevance |
| 🌐 **Bilingual UI** | English + Hindi throughout the interface |
| 📱 **Mobile-First** | Works on basic Android phones with 2G/3G |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Rural Youth (User)                       │
│              Mobile Phone / Basic Smartphone                 │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP
┌─────────────────────▼───────────────────────────────────────┐
│                  Frontend (index.html)                       │
│         Vanilla HTML/CSS/JS — No build step needed          │
│    • Chat UI  • Assessment  • Schemes  • Courses  • Careers │
└─────────────────────┬───────────────────────────────────────┘
                      │ REST API
┌─────────────────────▼───────────────────────────────────────┐
│               Backend — Flask (Python)                       │
│                                                             │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐   │
│  │ CareerAgent │  │ Data Layer   │  │  Interest Tool   │   │
│  │ (Orchestr.) │  │ Schemes/     │  │  Assessment      │   │
│  └──────┬──────┘  │ Courses/     │  └──────────────────┘   │
│         │         │ Career Paths │                          │
│         │         └──────────────┘                          │
└─────────┼───────────────────────────────────────────────────┘
          │ IBM watsonx.ai SDK
┌─────────▼───────────────────────────────────────────────────┐
│          IBM Cloud (Lite Plan — FREE)                        │
│    watsonx.ai → IBM Granite 3.1 8B Instruct                 │
│    Model ID: ibm/granite-3-1-8b-instruct                    │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- IBM Cloud account (free Lite plan at https://cloud.ibm.com/registration)

### Backend Setup
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate       # Windows
# source .venv/bin/activate  # Linux/Mac

pip install -r requirements.txt

cp .env.example .env
# Fill in IBM_API_KEY and IBM_PROJECT_ID in .env

python app.py
# → Server running at http://localhost:5000
```

### Frontend
Open `frontend/index.html` directly in any browser.
Or serve it:
```bash
cd frontend
python -m http.server 3000
# → Open http://localhost:3000
```

---

## 🔑 IBM Cloud Setup (Free Lite Plan)

1. **Sign up** at https://cloud.ibm.com/registration — free, no credit card
2. **Create Watson Machine Learning** instance → Lite plan (free)
3. **Open watsonx.ai** → Create project → copy **Project ID**
4. **IBM Cloud** → Manage → Access → API Keys → Create → copy **API Key**
5. Add both to `backend/.env`

---

## 📁 Project Structure

```
disha-ai-career-counselor/
├── README.md                     # This file
├── frontend/
│   └── index.html                # Complete single-page app
└── backend/
    ├── app.py                    # Flask REST API
    ├── config.py                 # IBM Cloud configuration
    ├── ibm_client.py             # IBM Granite / watsonx.ai client
    ├── requirements.txt
    ├── .env.example
    ├── Procfile                  # Cloud Run / Heroku deployment
    ├── agent/
    │   ├── career_agent.py       # AI agent orchestrator
    │   └── prompts.py            # Granite prompt templates
    ├── data/
    │   ├── government_schemes.py # 8 govt schemes knowledge base
    │   ├── online_courses.py     # 10 free online courses
    │   └── career_paths.py       # 10 rural career paths
    └── tools/
        └── interest_assessment.py # Interest quiz logic
```

---

## 🌍 Impact

| Metric | Value |
|--------|-------|
| Target beneficiaries | Rural youth aged 15-35 |
| States covered | Pan-India (schemes are national) |
| Languages | English + Hindi (bilingual) |
| Device requirement | Basic Android, 2G connectivity |
| Cost to user | **Zero** — uses IBM Cloud Lite (free tier) |

---

## 🛠️ Technology Stack

| Layer | Technology |
|-------|-----------|
| AI Model | **IBM Granite 3.1 8B Instruct** (IBM Cloud Lite) |
| AI Platform | **IBM watsonx.ai** (ibm-watsonx-ai SDK) |
| Backend | Python 3.10+, Flask, Flask-CORS |
| Frontend | Vanilla HTML5 / CSS3 / JavaScript (ES6+) |
| Data | Curated Python dictionaries (no external DB needed) |
| Deployment | Any: local, IBM Code Engine, Cloud Run, Heroku |

---

## 📜 License
MIT — free to use, adapt, and deploy for social impact.

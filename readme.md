#  DeepResearch AI Copilot

## Overview
DeepResearch AI Copilot is a full-stack **LLM-powered Agentic AI research system** that transforms a broad user query into structured research through a **Planner → Researcher → Reviewer** pipeline.

It demonstrates:
- Prompt Engineering
- Agentic AI Workflows
- Human-in-the-Loop Review
- FastAPI Backend Development
- Streamlit Frontend Engineering
- API Orchestration
- Structured Research Pipelines

---

# How It Works

## Step 1 — Query Input
User enters a broad research problem.

### Example:
**“Find AI startups and research papers in climate tech”**

---

## Step 2 — Planner Agent
Claude parses the query into focused sub-questions.

### Output:
- Structured sub-questions
- Focus areas
- Session ID

---

## Step 3 — Researcher Agent
Tavily + external retrieval gathers grounded research for each sub-question.

### Output:
- Research findings
- Sources
- Synthesized answers

---

## Step 4 — Reviewer Agent
Claude reviews quality, strengths, gaps, and recommendation.

### Output:
- Quality Score
- Strengths
- Gaps
- Final Recommendation

---

# Pipeline Architecture

```txt
User Query
   ↓
Streamlit Frontend
   ↓
FastAPI Backend
   ↓
Planner Agent (Claude)
   ↓
Sub-question Decomposition
   ↓
Researcher Agent (Tavily/Web)
   ↓
Structured Research Results
   ↓
Reviewer Agent (Claude)
   ↓
Final Report
````

---
# Tech Stack

## Frontend

* Streamlit

## Backend

* FastAPI
* Uvicorn


## LLM

* Anthropic Claude

## Research / Retrieval

* Tavily API

## Validation

* Pydantic

## Utilities

* Requests
* Python-dotenv

---

## Key Skills Learned

* Prompt Engineering
* System Prompt Design
* Agentic AI Workflow Building
* LLM API Integration
* FastAPI Endpoint Design
* REST API Development
* Streamlit Dashboard Development
* Human-in-the-Loop Systems
* JSON Parsing & Validation
* Session Management
* Debugging Full-Stack AI Systems

---

## Project Structure

```txt
deepresearch-copilot/
│
├── backend/
│   ├── main.py
│   ├── planner.py
│   ├── researcher.py
│   ├── reviewer.py
│   ├── schemas.py
│   ├── utils.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   └── app.py
│
└── README.md
```

---

#  API Endpoints

## `POST /research/plan`

Generate structured research plan

## `POST /research/{session_id}/execute`

Execute deep research

## `POST /research/{session_id}/review`

Run final review

---

#  requirements.txt

```txt
fastapi==0.111.0
uvicorn==0.29.0
streamlit==1.35.0
pydantic==2.7.0
anthropic==0.28.0
tavily-python==0.3.3
python-dotenv==1.0.1
requests==2.31.0
httpx==0.27.0
```

---

# Setup & Run

## Clone Repository

```bash
git clone <your-repo-link>
cd deepresearch-copilot
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows:

```bash
.\venv\Scripts\activate
```

### Mac/Linux:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## Add API Keys

Create `backend/.env`

```env
ANTHROPIC_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```

---

## Run Backend

```bash
cd backend
uvicorn main:app --reload
```

---

## Run Frontend

Open new terminal:

```bash
cd frontend
streamlit run app.py
```

---

# Demo

Add your UI walkthrough video link here:
**Google Drive / YouTube Demo**

---

# Security

API keys are stored locally in `.env` and excluded from GitHub for security and cost protection.

---

# Future Improvements

* Multi-LLM Orchestration
* RAG + Vector Database
* Citation Ranking
* Exportable PDF Reports
* Startup Intelligence Layer

---

# Author

**Karan Mori**

```
```

# 🔬 DeepResearch AI Copilot

[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Anthropic Claude](https://img.shields.io/badge/LLM-Anthropic%20Claude-D97706?style=flat-square)](https://www.anthropic.com/)
[![Tavily](https://img.shields.io/badge/Search-Tavily-2563EB?style=flat-square)](https://tavily.com/)
[![Pydantic](https://img.shields.io/badge/Validation-Pydantic-E11D48?style=flat-square&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)

DeepResearch AI Copilot is a production-grade, full-stack, LLM-powered **Agentic AI research system**. It transforms broad, open-ended user queries into high-density, structured research intelligence through an automated, multi-stage **Planner → Researcher → Reviewer** pipeline featuring explicit Human-in-the-Loop (HITL) checkpoints.

---

## 🎯 Architectural Overview & Core Workflows

Traditional AI workflows suffer from single-turn hallucinations or shallow retrieval layers. This engine mitigates this by breaking down a high-level research goal into a deterministic, state-managed execution loop:

```mermaid
graph LR
    A[User Query] --> B[Planner Agent<br/>Decomposed Sub-questions]
    B --> C[Researcher Agent<br/>Targeted Web Crawling]
    C --> D[Reviewer Agent<br/>Quality Audit & Scoring]
    D --> E[Final Synthesis<br/>Structured Report]
    
    style A fill:#E8F4F8,stroke:#2C3E50,stroke-width:2px,color:#000
    style B fill:#D5E8D4,stroke:#2C3E50,stroke-width:2px,color:#000
    style C fill:#FFF2CC,stroke:#2C3E50,stroke-width:2px,color:#000
    style D fill:#F8CECC,stroke:#2C3E50,stroke-width:2px,color:#000
    style E fill:#E1D5E7,stroke:#2C3E50,stroke-width:3px,color:#000
```

### 🔄 Multi-Stage Pipeline Breakdown

### 📋 Step 1 — Query Ingestion
The user inputs an abstract research prompt.
* **Example:** *“Find AI startups and research papers in climate tech targeting carbon capture tracking.”*

### 🧠 Step 2 — Planner Agent
Driven by Anthropic Claude via structured system prompts.
* **Responsibilities:** Instruction prompting, query decomposition, boundary conditioning, and multi-variable session creation.
* **Output:** A strict schema payload featuring an generated `session_id`, scope definitions, and isolated sub-questions.

### 🔍 Step 3 — Researcher Agent
Orchestrates parallel asynchronous lookups against deep web indices via specialized APIs.
* **Responsibilities:** Context retrieval chunking, source verification, mapping provenance tracking data, and raw data extraction.
* **Output:** Deeply cited answer matrices corresponding to individual question slices.

### ⚖️ Step 4 — Reviewer Agent
Acts as an isolated automated audit layer evaluating data freshness, completeness, and context gaps.
* **Responsibilities:** Automated gap analysis, quantitative scoring metrics generation, and alignment validation against the primary session plan.
* **Output:** Final Numerical Quality Score, comprehensive evaluation summaries, and ready state validation status.

---

## 🏗️ System Architecture & Data Flow

```text
       [ User Query ]
             │
             ▼
    ┌─────────────────┐
    │  Streamlit UI   │ ◄─── (Human-in-the-Loop Reviews & Approvals)
    └────────┬────────┘
             │ HTTP REST
             ▼
    ┌─────────────────┐
    │ FastAPI Backend │
    └────────┬────────┘
             │
             ├─► [1] Planner Agent (Claude) ──► Generates Sub-Questions (JSON)
             │
             ├─► [2] Researcher Agent       ──► Web Retrieval & Tool Chaining (Tavily)
             │
             └─► [3] Reviewer Agent (Claude)──► Performs Gap Analysis & Quality Audit
             │
             ▼
   [ Final Structured Report ]

```

---

## 💻 Tech Stack & Dependencies

* **Frontend Framework:** `Streamlit` — Build modular interface layouts, state-management components, and intervention hooks.
* **API Ingress Routing:** `FastAPI` + `Uvicorn` — Async-capable HTTP server featuring structural endpoint exceptions, type hinting, and rapid response cycles.
* **Data Validation Scaffolding:** `Pydantic` — Runtime parsing protocols enforcing schema-compliance structures on incoming requests and structured LLM JSON outputs.
* **Foundation Reasoning Models:** `Anthropic Claude API` — Drives the system planning layer, synthesizes scattered texts, and analyzes output validity.
* **Search Augmentation Engine:** `Tavily API` — Purpose-built crawler interface engineered for native LLM pipeline integration.

---

## 📂 Project Directory Structure

```text
deepresearch-copilot/
│
├── backend/
│   ├── main.py          # FastAPI application server entrypoint, initialization, and routing
│   ├── planner.py       # Planner Agent logic, prompt design patterns, and context compilation
│   ├── researcher.py    # Researcher Agent interaction hooks, tool chaining, and search logic
│   ├── reviewer.py      # Reviewer Agent code verification metrics and audit processing loops
│   ├── schemas.py       # Ingress/Egress data validation structures using Pydantic models
│   ├── utils.py         # System helper modules (logging components, token parsers, state utilities)
│   ├── requirements.txt # Rigidly pinned backend environment package versions
│   └── .env             # Dynamic environment boundary configurations (Git-ignored)
│
├── frontend/
│   └── app.py           # Reactive UI layout structure, state configuration, and consumer loops
│
└── README.md            # Master system architecture layout and infrastructure guide

```

---

## 📌 Production API Endpoints

### 1. Initialize System Scope

* **Route:** `POST /research/plan`
* **Purpose:** Processes a raw, unstructured research prompt and decomposes it into target data slices.

### 2. Trigger Targeted Crawlers

* **Route:** `POST /research/{session_id}/execute`
* **Purpose:** Runs deep indexing queries for each question component using automated search loops.

### 3. Evaluate Output Quality

* **Route:** `POST /research/{session_id}/review`
* **Purpose:** Audits response payload strings against accuracy parameters and marks processing flags complete.

---

## 🛠️ Step-by-Step Setup & Execution

### 1. Clone & Navigate

```bash
git clone <your-repo-link>
cd deepresearch-copilot

```

### 2. Environment Virtualization

```bash
# Initialize Environment
python -m venv venv

# Windows Deployment:
.\venv\Scripts\activate

# Unix/macOS Deployment:
source venv/bin/activate

```

### 3. Ingest Package Manifest

```bash
pip install -r backend/requirements.txt

```

### 4. Configuration Layer Management

Construct a local `.env` payload inside the root of your `/backend` workspace:

```env
ANTHROPIC_API_KEY=your_production_anthropic_key_here
TAVILY_API_KEY=your_production_tavily_key_here

```

> 🔐 **Security Invariant Notice:** The `.env` template context is explicitly blacklisted within the `.gitignore` setup layer to protect cloud limits and private access vectors.

### 5. Launch Infrastructure Workspaces

Run the backend web workers inside the primary terminal window:

```bash
cd backend
uvicorn main:app --reload

```

Spawn the client management dashboard in a secondary instance:

```bash
cd frontend
streamlit run app.py

```

---

## 🎥 Workspace Demo & User Experience

Explore the dynamic telemetry panels and Human-in-the-Loop review steps by checking out the walkthrough:

👉 **[Watch the DeepResearch AI Copilot Demo Walkthrough Video Here](https://drive.google.com/file/d/179qWB-Je8kb1FRQOIKz2s5jCk18M65gg/view)**

---

## 📈 Future System Extensions

* [ ] **Cross-Model Synthesis Panels:** Orchestrate simultaneous evaluations between Claude, GPT-4o, and Gemini models.
* [ ] **State Persistence Layers:** Implement long-term vector database storage architectures (e.g., Pinecone or ChromaDB) to power historical RAG memory structures.
* [ ] **Algorithmic Citation Ranking:** Add automated relevance scoring matrices to source lookups.
* [ ] **Document Compilers:** Build structural multi-format print engines (e.g., PDF generation pipelines).

---

## 👨‍💻 Author Profile

**Karan Mori**
*AI/ML Engineer | Agentic AI Systems Architect *

---

## 🛠️ Applied Engineering Competencies Showcased

| Domain Area | Technical Implementation Metric |
| --- | --- |
| **Agentic AI Workflows** | Successfully decoupled systemic logic into isolated roles executing clear tasks within independent processing stages. |
| **Structured Output Paradigms** | Eliminated JSON syntax failures and data drift by nesting model loops inside strict validation frameworks. |
| **Full-Stack Systems Chaining** | Engineered non-blocking asynchronous REST pathways to seamlessly route state data updates to client dashboards. |
| **Product Engineering & Grounding** | Replaced generalized chat components with a state-aware execution layout optimized for verified industrial lookups. |

```

```

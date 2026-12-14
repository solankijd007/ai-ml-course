# AI/ML Developer Roadmap — Zero to Job-Ready (180 Days)

Practical **Applied AI & ML Engineering** learning repository designed for daily VS Code practice, structured revision, and building a GitHub portfolio.

> **Target Role:** Applied AI Engineer / Generative AI Developer / Junior AI-ML Engineer  
> **Profile:** Python (Basic) → Job-Ready | Maths (Average) | Daily Practice: **4 hours/day** | Approach: **30% Theory + 70% Practical**  
> **Existing Advantage:** Node.js, React/Next.js, TypeScript, REST APIs, PostgreSQL

---

## 🗺️ 6-Month Course Structure

| Phase | Folder | Duration | Focus Area | Monthly Capstone Project |
| :--- | :--- | :--- | :--- | :--- |
| **Month 1** | [`01-python-data-science/`](./01-python-data-science/README.md) | Days 01–30 (Weeks 1–4) | Python Fundamentals, OOP, NumPy, Pandas, Matplotlib, Seaborn | [Sales Data Analyzer](./01-python-data-science/project-sales-data-analyzer/README.md) |
| **Month 2** | [`02-machine-learning/`](./02-machine-learning/README.md) | Days 31–60 (Weeks 5–8) | ML Math, Supervised & Unsupervised ML, 7 Algorithms, Evaluation | [Customer Churn Prediction](./02-machine-learning/project-customer-churn-prediction/README.md) |
| **Month 3** | [`03-deep-learning/`](./03-deep-learning/README.md) | Days 61–90 (Weeks 9–12) | Neural Networks, PyTorch, CNN, RNN, Transformers, Embeddings | [Image Classification + FastAPI](./03-deep-learning/project-image-classification/README.md) |
| **Month 4** | [`04-genai-llm-rag/`](./04-genai-llm-rag/README.md) | Days 91–120 (Weeks 13–16) | LLM Fundamentals, OpenAI/Gemini/Claude APIs, pgvector, RAG | [Company Knowledge Chatbot](./04-genai-llm-rag/project-company-knowledge-chatbot/README.md) |
| **Month 5** | [`05-ai-agents-mcp/`](./05-ai-agents-mcp/README.md) | Days 121–150 (Weeks 17–20) | Tool Calling, AI Agents, LangChain, LangGraph, MCP, Evals & Guardrails | [AI Business Assistant](./05-ai-agents-mcp/project-ai-business-assistant/README.md) |
| **Month 6** | [`06-production-portfolio/`](./06-production-portfolio/README.md) | Days 151–180 (Weeks 21–24) | FastAPI Advanced, Docker, CI/CD, AWS, Langfuse, SaaS Portfolio | [AI-Powered Business Management SaaS](./06-production-portfolio/project-ai-saas-business-assistant/README.md) |

---

## 🛠️ Tech Stack Covered

- **Languages:** Python (Primary), JavaScript / TypeScript (Frontend & Full-Stack integration), SQL
- **Data & ML:** NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, PyTorch, Hugging Face Transformers
- **AI Engineering:** OpenAI API, Gemini API, Claude API, LangChain, LangGraph, LlamaIndex, Pydantic, MCP
- **Backend & Databases:** FastAPI, PostgreSQL + `pgvector`, Redis, REST APIs, WebSockets
- **Production & Evaluation:** Git/GitHub, Docker + Docker Compose, GitHub Actions, AWS (EC2, S3, IAM, RDS, ECR, CloudWatch), Langfuse, Ragas, DeepEval, MLflow, `pytest`

---

## ⏱️ Daily Study Timetable (4 Hours/Day)

| Time | Activity |
| :--- | :--- |
| **60 min** | Theory & core concepts (`30%`) |
| **60 min** | Typing & running code examples yourself in VS Code |
| **60 min** | Mini project / practical implementation |
| **30 min** | Practice exercises (without looking at solutions) |
| **30 min** | Progress test, revision notes (`notes/`), & English technical vocabulary |

> **Golden Rule:** Never just copy-paste and run code. Type every example manually, tweak inputs, and observe outputs. Every **7th day** is a dedicated revision & assessment day.

---

## 🚀 Quick Start in VS Code

1. **Open the repo in VS Code:**
   ```bash
   cd /home/swaggy/ai-ml-course
   code .
   ```
2. **Activate virtual environment** (VS Code terminal auto-activates `.venv` when configured):
   ```bash
   source .venv/bin/activate
   ```
3. **Start Day 1:**
   Open [`01-python-data-science/week-01-python-basics/day-01/README.md`](./01-python-data-science/week-01-python-basics/day-01/README.md) and run:
   ```bash
   python 01-python-data-science/week-01-python-basics/day-01/day01.py
   ```
4. **Create a folder for any new day automatically:**
   ```bash
   python scripts/new_day.py 2 "Python Conditions and Loops"
   ```

---

## 📂 Revision & Tracking Files

- [`PROGRESS_TRACKER.md`](./PROGRESS_TRACKER.md) — 24-Week checklist, 180-day log, and weekly test scores
- [`docs/COURSE_ROADMAP.md`](./docs/COURSE_ROADMAP.md) — Complete syllabus, resources, and topics to skip for now
- [`notes/revision-cheat-sheet.md`](./notes/revision-cheat-sheet.md) — Quick revision notes across Python, ML, DL, GenAI, Agents
- [`notes/tech-vocabulary.md`](./notes/tech-vocabulary.md) — Daily English technical terms log

---

## 🔄 Daily GitHub Save Workflow

Save your daily progress at the end of every study session:

```bash
git status
git add .
git commit -m "Day 01: Python basics, variables, data types, and student analyzer"
git push origin main
```

First-time GitHub push setup:
```bash
# 1. Create a new empty repository on GitHub (e.g., ai-ml-course)
# 2. Link remote and push:
git remote add origin https://github.com/<your-username>/ai-ml-course.git
git push -u origin main
```

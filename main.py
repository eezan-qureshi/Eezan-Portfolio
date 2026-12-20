"""Eezan Ahmed Qureshi portfolio backend (FastAPI).

Run:  uvicorn main:app --reload
Open: http://127.0.0.1:8000
"""
import json
import re
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE = Path(__file__).parent
MESSAGES_FILE = BASE / "messages.json"

PROFILE = {
    "name": "Eezan Ahmed Qureshi",
    "roles": ["AI Agent Developer", "RAG & LLM Builder", "Data & ML Student", "Software Problem Solver"],
    "summary": "Computer Science student with a versatile foundation in software development, data analysis, machine learning, web technologies, databases and AI applications.",
    "about": [
        "I’m a Computer Science student at Mohammad Ali Jinnah University (MAJU), Karachi. My academic projects cover data exploration, predictive modelling, retrieval-augmented generation (RAG) and multi-agent systems.",
        "Alongside tech, I have worked in a banking HR environment, designed newspaper layouts and taught in a classroom. I’m adaptable, detail-oriented and eager to contribute to IT, software, data or AI-focused roles while continuously developing practical skills.",
    ],
    "stats": [
        {"n": 4, "label": "AI projects"},
        {"n": 13, "label": "week AI training"},
        {"n": 3, "label": "work roles"},
        {"n": 9, "label": "certs & badges"},
    ],
    "links": {
        "github": "https://github.com/eezan-qureshi",
        "linkedin": "https://www.linkedin.com/in/eezan-qureshi-b1590940b",
        "email": "eezanfrr1@gmail.com",
        "phone": "+92 321 2288038",
    },
    "projects": [
        {
            "id": "voice", "num": 1, "cat": "agent", "title": "Business Voice Agent",
            "short": "Roman Urdu voice assistant for shop records.",
            "long": "A business voice assistant that takes Roman Urdu voice or text commands and uses LLM agents with speech recognition to manage udhaar, cash sales, inventory and collection records.",
            "tech": ["LLM Agents", "Speech Recognition", "Roman Urdu", "Voice"],
            "github": "https://github.com/eezan-qureshi/Business_Voice_Agent.git",
        },
        {
            "id": "trip", "num": 2, "cat": "agent", "title": "Trip Planner Agent",
            "short": "Multi-agent planner with human approval.",
            "long": "A LangGraph and Streamlit multi-agent planner with budget tools, itinerary generation, a supervisor agent, human approval step and SQLite memory.",
            "tech": ["LangGraph", "Streamlit", "SQLite", "Multi-Agent", "Tool Calling"],
            "github": "https://github.com/eezan-qureshi/Trip-Planner-Agent-Langgraph.git",
        },
        {
            "id": "bank", "num": 3, "cat": "rag", "title": "My Bank RAG Chatbot",
            "short": "PDF-based banking chatbot with an evaluation dashboard.",
            "long": "A PDF-based RAG chatbot built with Streamlit, ChromaDB and Groq. It has SQLite chat memory, English and Roman Urdu support, and an evaluation dashboard.",
            "tech": ["RAG", "Streamlit", "ChromaDB", "Groq", "SQLite", "Roman Urdu"],
            "github": "https://github.com/eezan-qureshi/My-Bank-RAG-Chatbot.git",
        },
        {
            "id": "study", "num": 4, "cat": "agent", "title": "Study Buddy (CrewAI)",
            "short": "Four-agent study assistant.",
            "long": "A four-agent CrewAI study assistant with a Researcher, Explainer, Quiz Maker and Reviewer, wrapped in a Streamlit interface.",
            "tech": ["CrewAI", "Multi-Agent", "Streamlit"],
            "github": "https://github.com/eezan-qureshi/Study-Buddy-Crewai.git",
        },
    ],
    "experience": [
        {"role": "HR Intern", "org": "Habib Metro Bank, Head Office", "when": "Aug 2026 – Sep 2026",
         "points": ["Assisted with daily HR operations, documentation and office coordination.", "Worked on employee profiling and verification, and gained practical exposure to banking software systems."]},
        {"role": "Newspaper Designer", "org": "Business Recorder", "when": "Oct 2025 – Mar 2026",
         "points": ["Designed newspaper layouts and coordinated with the editorial team.", "Completed assigned work accurately and met publication deadlines."]},
        {"role": "Teaching", "org": "Institute of Commerce & Science", "when": "Sep 2023 – May 2024",
         "points": ["Taught students in a classroom environment.", "Strengthened communication, presentation and classroom management skills."]},
    ],
    "training": {
        "title": "Python for AI", "where": "Ashreitech Academy, NASTP",
        "points": ["13-week training covering Python, OOP, NumPy, Pandas, EDA, visualization, classical ML and neural networks.",
                   "Covered PyTorch, CNNs, NLP, LLMs, transformers, prompting, LLM APIs, embeddings, vector databases and RAG pipelines.",
                   "Practiced AI agents, tool calling, MCP, LangGraph and voice integrations."],
    },
    "education": [
        {"title": "BS Computer Science", "where": "Mohammad Ali Jinnah University (MAJU), Karachi", "note": "Currently enrolled"},
        {"title": "Intermediate", "where": "St. Patrick’s College, Karachi", "note": ""},
        {"title": "Matriculation", "where": "Rose Petal School, Karachi", "note": ""},
    ],
    "skills": [
        {"group": "Programming & Web", "items": ["Python", "C++", "SQL", "HTML/CSS", "WordPress"]},
        {"group": "Data & ML", "items": ["NumPy", "Pandas", "EDA", "Matplotlib", "Seaborn", "Scikit-learn", "PyTorch", "Machine Learning", "Deep Learning", "NLP"]},
        {"group": "AI Engineering", "items": ["LLMs", "RAG", "Embeddings", "Vector Databases", "LangChain", "LangGraph", "CrewAI", "MCP", "Tool Calling"]},
        {"group": "Professional", "items": ["Teamwork", "Communication", "Microsoft Office"]},
    ],
    "certs": [
        "Introduction to Modern Database Systems — Saylor Academy",
        "Industrial Networking Essentials — Cisco Networking Academy",
        "SEO — DigiSkills.pk",
        "Web Development (WordPress) — DigiSkills.pk, JDC Foundation",
        "HTML5 with Responsive Web Design — Aptech Computer Education",
        "Freelancing — DigiSkills.pk",
        "Video Editing, Animation and Vlogging — DigiSkills.pk",
        "Microsoft Badge: Discover Data Analysis (Aug 2026)",
        "Microsoft Badge: Get Started Building with Power BI (Aug 2026)",
    ],
    "languages": ["English", "Urdu"],
}

FAQ = [
    (["study", "university", "maju", "degree", "education", "student", "college"],
     "Eezan is a BS Computer Science student at MAJU, Karachi (currently enrolled). Before that: Intermediate at St. Patrick’s College and Matriculation at Rose Petal School."),
    (["project", "built", "build", "made", "work on"],
     "He built 4 AI projects: Business Voice Agent, Trip Planner Agent (LangGraph), My Bank RAG Chatbot and Study Buddy (CrewAI). Type a project name for details."),
    (["voice", "udhaar", "roman urdu", "speech"],
     "Business Voice Agent: a Roman Urdu voice/text assistant using LLM agents and speech recognition to handle udhaar, cash sales, inventory and collection records."),
    (["trip", "planner", "langgraph", "travel"],
     "Trip Planner Agent: a LangGraph + Streamlit multi-agent planner with budget tools, itinerary generation, a supervisor, human approval and SQLite memory."),
    (["bank rag", "rag", "chroma", "chatbot", "groq"],
     "My Bank RAG Chatbot: a PDF-based RAG chatbot with Streamlit, ChromaDB and Groq, SQLite chat memory, English/Roman Urdu support and an evaluation dashboard."),
    (["crew", "study buddy", "crewai"],
     "Study Buddy: a four-agent CrewAI assistant (Researcher, Explainer, Quiz Maker, Reviewer) with a Streamlit interface."),
    (["skill", "tool", "tech", "stack", "python", "pytorch", "langchain"],
     "Python, C++, SQL, HTML/CSS, WordPress, NumPy, Pandas, Scikit-learn, PyTorch, LLMs, RAG, vector databases, LangChain, LangGraph, CrewAI, MCP and tool calling."),
    (["experience", "job", "intern", "habib", "bank", "recorder", "newspaper", "teach"],
     "HR Intern at Habib Metro Bank Head Office (Aug–Sep 2026), Newspaper Designer at Business Recorder (Oct 2025–Mar 2026), and Teaching at Institute of Commerce & Science (Sep 2023–May 2024)."),
    (["train", "course", "ashreitech", "nastp", "certif", "badge"],
     "He completed a 13-week Python for AI training at Ashreitech Academy, NASTP, and holds certifications from Saylor, Cisco, DigiSkills.pk, Aptech and two Microsoft Learn badges."),
    (["contact", "email", "mail", "phone", "hire", "reach", "linkedin", "github"],
     "Email: eezanfrr1@gmail.com. Phone: +92 321 2288038. GitHub: github.com/eezan-qureshi. You can also use the contact form on this page."),
    (["hello", "hi", "hey", "salam", "assalam"],
     "Hello! Ask about Eezan’s projects, skills, experience, training or contact details."),
    (["language", "urdu", "english", "speak"],
     "Eezan speaks English and Urdu."),
    (["where", "location", "city", "karachi"],
     "Eezan is based in Karachi, Pakistan."),
]
FALLBACK = "No match for that. Try: projects, skills, experience, training, contact."


def answer(question: str) -> str:
    q = question.lower()
    best, best_score = None, 0
    for keys, reply in FAQ:
        score = sum(1 for k in keys if re.search(r"\b" + re.escape(k), q))
        if score > best_score:
            best, best_score = reply, score
    return best or FALLBACK


class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=300)


class ContactIn(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    email: str = Field(min_length=3, max_length=120, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    message: str = Field(min_length=3, max_length=1500)


app = FastAPI(title="Eezan Ahmed Qureshi Portfolio")


@app.get("/api/profile")
def get_profile():
    return PROFILE


@app.post("/api/chat")
def chat(body: ChatIn):
    return {"reply": answer(body.message)}


@app.post("/api/contact")
def contact(body: ContactIn):
    try:
        items = json.loads(MESSAGES_FILE.read_text("utf-8")) if MESSAGES_FILE.exists() else []
    except json.JSONDecodeError:
        items = []
    items.append({**body.model_dump(), "time": datetime.now().isoformat(timespec="seconds")})
    try:
        MESSAGES_FILE.write_text(json.dumps(items, indent=2, ensure_ascii=False), "utf-8")
    except OSError as e:
        raise HTTPException(500, "Could not save message") from e
    return {"ok": True}


@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")


app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

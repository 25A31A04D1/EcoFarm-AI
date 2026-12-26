from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json
import re
import unicodedata
from pathlib import Path

app = FastAPI(title="EcoFarm AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"
# Load Agricultural Knowledge Base

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge_base" / "agriculture_knowledge.json"


def load_knowledge():
    try:
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)["knowledge_base"]
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return []
# Search Agricultural Knowledge Base

def search_knowledge(question):
    knowledge = load_knowledge()

    question = unicodedata.normalize("NFC", question.lower())

    question = "".join(
      char if char.isalnum()
      or unicodedata.category(char).startswith("M")
      or char.isspace()
      else " "
      for char in question
    )

    question = re.sub(r"\s+", " ", question).strip()

    results = []

    for item in knowledge:
        score = 0

        topic = item.get("topic", "").lower()

        if topic and topic in question:
            score += 5

        for keyword in item.get("keywords", []):
            keyword = keyword.lower().strip()

            if keyword and keyword in question:
                score += 4

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda result: result[0], reverse=True)

    return [item for score, item in results[:3]]
class FarmerQuestion(BaseModel):
    question: str
    language: str = "English"
    crop: str = "Not specified"
    symptoms: str = "Not specified"
    location: str = "Not specified"
    soil_type: str = "Not specified"
    soil_ph: str = "Not specified"
    soil_details: str = "Not specified"
    water_source: str = "Not specified"
    irrigation: str = "Not specified"
    water_problem: str = "Not specified"

@app.get("/")
def home():
    return {
        "message": "Welcome to EcoFarm AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask")
def ask_farmer(data: FarmerQuestion):
    matched_knowledge = search_knowledge(data.question)

    knowledge_context = ""

    for item in matched_knowledge:
        knowledge_context += f"\nTopic: {item['topic']}\n"
        knowledge_context += "\n".join(item["information"])
        knowledge_context += f"\nSource: {item['source']}\n"
    prompt = f"""
    You are EcoFarm AI, a responsible sustainable
    agriculture learning assistant.

    Reply in {data.language}.

    Farmer question:
    {data.question}
    Relevant agricultural knowledge:
    {knowledge_context}
    Selected crop:
    {data.crop}
    Pest or disease symptoms:
{data.symptoms}

Farming location:
{data.location}
Soil type:
{data.soil_type}

Soil pH:
{data.soil_ph}

Soil test details:
{data.soil_details}
Water source:
{data.water_source}

Irrigation method:
{data.irrigation}

Water problem:
{data.water_problem}


    Rules:
    1. Use simple language.
    2. Focus on environmentally responsible farming.
    3. Never invent agricultural facts or sources.
    4. Do not promise guaranteed crop results.
    5. Ask follow-up questions if details are unclear.
    6. Recommend an agricultural expert for uncertain
       pest or disease problems.
    7. Clearly state that your answer is experimental
       and not verified against our knowledge base.
    8. Use the relevant agricultural knowledge provided above when answering.
    9. If no relevant knowledge is available, clearly say that the knowledge base has no matching information.
    10. Never claim an answer is verified unless the provided source directly supports it.
    11. Mention the source name when using knowledge base information.
    12. Separate facts from suggestions.
    13. Use knowledge-base information only when relevant.
    14. If information is insufficient, clearly say so.
    15. Never invent research findings or source references.
    """

    try:
        response = requests.post(
            OLLAMA_URL,
           json={
    "model": MODEL,
    "prompt": prompt,
    "stream": False,
    "options": {
        "num_predict": 180
    }
},
            timeout=180
        )

        response.raise_for_status()
        result = response.json()

        return {
            "answer": result["response"],
            "language": data.language,
            "model": MODEL,
            "verified": False,
            "verification_status": "Not independently verified",
            "knowledge_base_used": len(matched_knowledge) > 0,
            "ai_generated": True,
            "knowledge_base_version": "2.0",
            "total_knowledge_topics": len(load_knowledge()),
            "matched_sources": len(matched_knowledge),
            "sources": [
        {
            "topic": item["topic"],
            "source": item["source"],
            "source_url": item["source_url"]
        }
        for item in matched_knowledge
    ]
        }

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Ollama is not running. Start Ollama first."
        )

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="AI model request failed. Please try again."
        )
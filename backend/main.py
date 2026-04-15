from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from db import Base, engine , SessionLocal
from models import ContentIdea
from sqlalchemy.orm import Session
import google.generativeai as genai
import json

from fastapi import HTTPException
Base.metadata.create_all(bind=engine)
apiKey="AJzaSyABNHO2drdqu-0lY0Y5nKSor0wlbwX3AQs"
genai.configure(api_key=apiKey)

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


import json
import re

def generate_ideas(niche, goal):
    prompt = f"""
    Give 5 content ideas.

    Niche: {niche}
    Goal: {goal}

    Return ONLY JSON. No explanation.
    Format:
    [
      {{
        "title": "",
        "format": "",
        "hook": ""
      }}
    ]
    """
    print("PROMPT GOING TO AI :",prompt)
    response = model.generate_content(prompt)

    raw = response.text.strip()

    raw = re.sub(r"```json|```", "", raw).strip()

    try:
        return json.loads(raw)
    except Exception as e:
        print("RAW GEMINI OUTPUT:\n", raw)  
        raise Exception("Invalid JSON from Gemini")  


@app.get("/")
def hello():
    return {
        "message":"Hello"
    }
    

@app.post("/content-ideas")
def create_ideas(niche: str, goal: str, db: Session = Depends(get_db)):
    ideas = generate_ideas(niche, goal)

    for idea in ideas:
        record = ContentIdea(
            niche=niche,
            goal=goal,
            title=idea["title"],
            format=idea["format"],
            hook=idea["hook"]
        )
        db.add(record)

    db.commit()
    return {"ideas": ideas}   


@app.get("/content-ideas")
def get_ideas(db: Session = Depends(get_db)):
    return db.query(ContentIdea).order_by(ContentIdea.created_at.desc()).all()


@app.delete("/flush")
def flush_data(db: Session = Depends(get_db)):
    try:
        deleted = db.query(ContentIdea).delete()
        db.commit()
        return {
            "message": "All content ideas deleted",
            "rows_deleted": deleted
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
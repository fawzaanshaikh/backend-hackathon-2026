from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from db import Base
from datetime import datetime

class ContentIdea(Base):
    __tablename__ = "content_ideas"

    id = Column(Integer, primary_key=True, index=True)
    niche = Column(String)
    goal = Column(String)
    title = Column(String)
    format = Column(String)
    hook = Column(Text)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
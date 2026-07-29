from sqlalchemy import Column, String, Text, DateTime, Integer
from datetime import datetime
from backend.db import Base

class Words(Base) :
    __tablename__ = "words"

    id = Column(Integer, primary_key=True, autoincrement=True)
    word = Column(String, nullable=False)
    meaning = Column(String)
    example = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

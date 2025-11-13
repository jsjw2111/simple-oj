from sqlalchemy import Column, Integer, String, Text, Boolean
from .database import Base

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(Text, nullable=False)
    language = Column(String(20), default="python")
    status = Column(String(20), default="pending")  # pending, running, accepted, wrong_answer, runtime_error, time_limit_exceeded
    output = Column(Text, nullable=True)
from sqlalchemy import Column, String, Float, Integer, DateTime, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Session(Base):
    __tablename__ = "sessions"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime, default=datetime.utcnow)
    smiles = Column(String)
    dye_name = Column(String)
    state_json = Column(Text)
    completed_at = Column(DateTime, nullable=True)

class HITLEvent(Base):
    __tablename__ = "hitl_events"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String)
    gate_id = Column(Integer)
    status = Column(String)
    engineer_id = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    comment = Column(Text, nullable=True)

class FeedbackEntry(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String)
    submitted_at = Column(DateTime, default=datetime.utcnow)
    actual_ks = Column(Float)
    actual_thermal = Column(Integer)
    actual_fixation = Column(Integer)
    features_json = Column(Text)
    notes = Column(Text, nullable=True)

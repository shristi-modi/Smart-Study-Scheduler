# app/models.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlalchemy.orm import relationship
from datetime import datetime  # <-- This is the missing import

from .database import Base

# --- Enums ---
class RevisionStatus(str, enum.Enum):
    pending = "pending"
    completed = "completed"

class RecallRating(str, enum.Enum):
    hard = "hard"
    good = "good"
    easy = "easy"

# --- Models ---
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    subjects = relationship("Subject", back_populates="owner")

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="subjects")
    sessions = relationship("StudySession", back_populates="subject")

class StudySession(Base):
    __tablename__ = "study_sessions"

    id = Column(Integer, primary_key=True, index=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime)
    topics_covered = Column(String)

    subject = relationship("Subject", back_populates="sessions")
    revisions = relationship("Revision", back_populates="session", cascade="all, delete-orphan")

class Revision(Base):
    __tablename__ = "revisions"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("study_sessions.id"))
    revision_date = Column(DateTime, nullable=False)
    status = Column(SQLAlchemyEnum(RevisionStatus), default=RevisionStatus.pending)
    recall_rating = Column(SQLAlchemyEnum(RecallRating), nullable=True)
    
    session = relationship("StudySession", back_populates="revisions")
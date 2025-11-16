# app/schemas.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .enums import RevisionStatus, RecallRating

# =================
# Base Schemas (for input)
# =================
class SubjectBase(BaseModel):
    name: str

class StudySessionBase(BaseModel):
    start_time: datetime
    end_time: Optional[datetime] = None
    topics_covered: Optional[str] = None

class RevisionBase(BaseModel):
    revision_date: datetime
    status: RevisionStatus = RevisionStatus.pending

class UserBase(BaseModel):
    username: str
    email: str

class RevisionRatingUpdate(BaseModel):
    recall_rating: RecallRating

# =================
# Schemas for Creating Data
# =================
class SubjectCreate(SubjectBase):
    pass

class StudySessionCreate(StudySessionBase):
    pass

class UserCreate(UserBase):
    password: str

# =================
# Schemas for Reading/Returning Data (structured to prevent loops)
# =================
class Subject(SubjectBase):
    id: int
    class Config:
        from_attributes = True

class StudySession(StudySessionBase):
    id: int
    topics_covered: Optional[str] = None
    subject: Subject # Nests the simple Subject schema

    class Config:
        from_attributes = True
        
class Revision(RevisionBase):
    id: int
    recall_rating: Optional[RecallRating] = None
    session: StudySession # Nests the StudySession schema

    class Config:
        from_attributes = True

class SubjectDetail(Subject):
    sessions: List[StudySession] = []

    class Config:
        from_attributes = True
        
class User(UserBase):
    id: int
    class Config:
        from_attributes = True
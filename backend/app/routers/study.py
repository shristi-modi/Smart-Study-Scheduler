# app/routers/study.py
import joblib
import pandas as pd
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from app import crud, models, schemas
from app.database import get_db

router = APIRouter(
    tags=["study"],
)

# --- Load the ML model and features ---
try:
    model = joblib.load("study_model.joblib")
    model_features = joblib.load("model_features.joblib")
except FileNotFoundError:
    model = None
    model_features = None

# === SUBJECT ENDPOINTS ===
@router.post("/users/{user_id}/subjects/", response_model=schemas.Subject)
def create_subject_for_user(user_id: int, subject: schemas.SubjectCreate, db: Session = Depends(get_db)):
    return crud.create_user_subject(db=db, subject=subject, user_id=user_id)

@router.get("/users/{user_id}/subjects/", response_model=List[schemas.Subject])
def read_subjects_for_user(user_id: int, db: Session = Depends(get_db)):
    subjects = crud.get_subjects_by_user(db, user_id=user_id)
    return subjects

@router.get("/subjects/{subject_id}", response_model=schemas.SubjectDetail)
def read_subject(subject_id: int, db: Session = Depends(get_db)):
    db_subject = crud.get_subject_by_id(db, subject_id=subject_id)
    if db_subject is None:
        raise HTTPException(status_code=404, detail="Subject not found")
    return db_subject

@router.put("/subjects/{subject_id}", response_model=schemas.Subject)
def update_subject_by_id(subject_id: int, subject: schemas.SubjectCreate, db: Session = Depends(get_db)):
    db_subject = crud.update_subject(db, subject_id=subject_id, subject=subject)
    if db_subject is None:
        raise HTTPException(status_code=404, detail="Subject not found")
    return db_subject

@router.delete("/subjects/{subject_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subject_by_id(subject_id: int, db: Session = Depends(get_db)):
    crud.delete_subject(db, subject_id=subject_id)
    return {"ok": True}

# === SESSION ENDPOINTS ===
@router.post("/subjects/{subject_id}/sessions/", response_model=schemas.StudySession)
def create_session_for_subject(subject_id: int, session: schemas.StudySessionCreate, db: Session = Depends(get_db)):
    return crud.create_study_session(db=db, session=session, subject_id=subject_id)
    
@router.put("/sessions/{session_id}/complete", response_model=schemas.StudySession)
def complete_session(session_id: int, db: Session = Depends(get_db)):
    completed_session = crud.complete_study_session(db, session_id=session_id)
    if not completed_session:
        raise HTTPException(status_code=404, detail="Session not found or already completed")
    return completed_session

# === REVISION & PROGRESS ENDPOINTS ===
@router.get("/users/{user_id}/revisions/", response_model=List[schemas.Revision])
def read_user_revisions(user_id: int, db: Session = Depends(get_db)):
    revisions = crud.get_revisions_by_user(db=db, user_id=user_id)
    return revisions

@router.get("/users/{user_id}/progress/", response_model=List[dict])
def read_user_progress(user_id: int, db: Session = Depends(get_db)):
    progress = crud.get_study_progress(db, user_id=user_id)
    return progress
    
@router.put("/revisions/{revision_id}/rate", response_model=schemas.Revision)
def rate_revision_endpoint(revision_id: int, rating_update: schemas.RevisionRatingUpdate, db: Session = Depends(get_db)):
    db_revision = crud.rate_revision(db, revision_id=revision_id, rating=rating_update.recall_rating)
    if not db_revision:
        raise HTTPException(status_code=404, detail="Revision not found")
    return db_revision
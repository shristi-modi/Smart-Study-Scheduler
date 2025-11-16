# app/crud.py
import joblib
import pandas as pd
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app import models, schemas
from app.crud_utils import get_password_hash, verify_password

# --- Load the ML model and features ---
try:
    model = joblib.load("study_model.joblib")
    model_features = joblib.load("model_features.joblib")
except FileNotFoundError:
    model = None
    model_features = None
    print("WARNING: Model files not found. Prediction endpoint will not work.")


# === User CRUD ===
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username=username)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(username=user.username, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# === Subject CRUD ===
def get_subject_by_id(db: Session, subject_id: int):
    return db.query(models.Subject).filter(models.Subject.id == subject_id).first()

def get_subjects_by_user(db: Session, user_id: int):
    return db.query(models.Subject).filter(models.Subject.user_id == user_id).all()
    
def create_user_subject(db: Session, subject: schemas.SubjectCreate, user_id: int):
    db_subject = models.Subject(**subject.dict(), user_id=user_id)
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject
    
def update_subject(db: Session, subject_id: int, subject: schemas.SubjectCreate):
    db_subject = db.query(models.Subject).filter(models.Subject.id == subject_id).first()
    if db_subject:
        db_subject.name = subject.name
        db.commit()
        db.refresh(db_subject)
    return db_subject

def delete_subject(db: Session, subject_id: int):
    db_subject = db.query(models.Subject).filter(models.Subject.id == subject_id).first()
    if db_subject:
        db.delete(db_subject)
        db.commit()
    return db_subject

# === Session CRUD ===
def create_study_session(db: Session, session: schemas.StudySessionCreate, subject_id: int):
    db_session = models.StudySession(**session.dict(), subject_id=subject_id)
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    first_revision_date = datetime.utcnow() + timedelta(days=1)
    db_revision = models.Revision(session_id=db_session.id, revision_date=first_revision_date)
    db.add(db_revision)
    db.commit()
    db.refresh(db_session)
    return db_session

# ... (We will add update/delete session logic later if needed)

def complete_study_session(db: Session, session_id: int):
    db_session = db.query(models.StudySession).filter(models.StudySession.id == session_id).first()
    if db_session and db_session.end_time is None:
        db_session.end_time = datetime.utcnow()
        db.commit()
        db.refresh(db_session)
    return db_session

# === Revision & Progress CRUD ===
def get_revisions_by_user(db: Session, user_id: int):
    return db.query(models.Revision)\
        .join(models.StudySession)\
        .join(models.Subject)\
        .filter(models.Subject.user_id == user_id, models.Revision.status == 'pending')\
        .order_by(models.Revision.revision_date.asc())\
        .all()

def rate_revision(db: Session, revision_id: int, rating: models.RecallRating):
    print(f"--- DEBUG: Searching for revision with ID: {revision_id} ---")
    db_revision = db.query(models.Revision).filter(models.Revision.id == revision_id).first()
    print(f"--- DEBUG: Query result from database: {db_revision} ---")

    if not db_revision or model is None:
        print("--- DEBUG: Revision not found in DB or ML model not loaded. ---")
        return None
    
    db_revision.recall_rating = rating
    db_revision.status = models.RevisionStatus.completed
    db.commit()
    db.refresh(db_revision)

    time_since_last_revision = (datetime.utcnow() - db_revision.session.start_time).days
    input_data = {
        "subject": db_revision.session.subject.name,
        "time_since_last_revision": time_since_last_revision,
        "previous_recall_rating": rating.value,
    }
    input_df = pd.DataFrame([input_data])
    input_processed = pd.get_dummies(input_df)
    final_input = input_processed.reindex(columns=model_features, fill_value=0)
    
    predicted_interval = model.predict(final_input)
    days_to_add = max(1, round(predicted_interval[0]))
    
    next_revision_date = datetime.utcnow() + timedelta(days=int(days_to_add))
    new_revision = models.Revision(session_id=db_revision.session_id, revision_date=next_revision_date)
    db.add(new_revision)
    db.commit()

    return db_revision

def get_study_progress(db: Session, user_id: int):
    # This function requires SQLAlchemy's `func`
    from sqlalchemy import func
    
    results = (
        db.query(
            models.Subject.name,
            func.sum(
                func.extract("epoch", models.StudySession.end_time)
                - func.extract("epoch", models.StudySession.start_time)
            ).label("total_duration_seconds"),
        )
        .join(models.StudySession, models.Subject.id == models.StudySession.subject_id)
        .filter(models.Subject.user_id == user_id)
        .filter(models.StudySession.end_time.is_not(None))
        .group_by(models.Subject.name)
        .all()
    )
    progress_data = [
        {"subject_name": name, "total_minutes": duration_seconds / 60 if duration_seconds else 0}
        for name, duration_seconds in results
    ]
    return progress_data
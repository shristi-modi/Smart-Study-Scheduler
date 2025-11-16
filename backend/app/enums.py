# app/enums.py
import enum

class RevisionStatus(str, enum.Enum):
    pending = "pending"
    completed = "completed"

class RecallRating(str, enum.Enum):
    hard = "hard"
    good = "good"
    easy = "easy"
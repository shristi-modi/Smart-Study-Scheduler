# app/routers/ml.py
import joblib
import pandas as pd
from fastapi import APIRouter
from pydantic import BaseModel

# 1. Load the trained model and features
model = joblib.load("study_model.joblib")
model_features = joblib.load("model_features.joblib")

router = APIRouter(
    prefix="/ml",
    tags=["machine_learning"]
)

# 2. Define the input data structure using Pydantic
class PredictionInput(BaseModel):
    subject: str
    time_since_last_revision: int
    previous_recall_rating: str # "hard", "good", or "easy"

# 3. Create the prediction endpoint
@router.post("/predict_next_interval")
def predict_next_interval(input_data: PredictionInput):
    # Create a pandas DataFrame from the input data
    input_df = pd.DataFrame([input_data.dict()])

    # One-hot encode the categorical features
    input_processed = pd.get_dummies(input_df)
    
    # Align the columns of the input data with the model's features
    # This adds missing columns with a value of 0
    final_input = input_processed.reindex(columns=model_features, fill_value=0)

    # Make the prediction
    prediction = model.predict(final_input)
    
    # Return the result
    return {"predicted_interval_days": round(prediction[0])}
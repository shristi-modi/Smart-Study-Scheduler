# generate_dataset.py
import pandas as pd
import random
from datetime import timedelta

# --- Configuration ---
NUM_USERS = 10
SUBJECTS = ["Mathematics", "History", "Physics", "Chemistry", "Literature"]
RECORDS_TO_GENERATE = 5000
RECALL_RATINGS = ["hard", "good", "easy"]

# --- Simulation Logic ---
data = []

for _ in range(RECORDS_TO_GENERATE):
    user_id = random.randint(1, NUM_USERS)
    subject = random.choice(SUBJECTS)
    
    # Simulate how long it's been since the last revision
    time_since_last_revision = random.randint(1, 30) # days
    
    # Simulate the user's recall rating from that last revision
    previous_recall_rating = random.choice(RECALL_RATINGS)
    
    # This is the core logic for our synthetic data
    # We define a "correct" next interval based on the recall rating
    if previous_recall_rating == "hard":
        # If it was hard, the next review should be soon
        optimal_next_interval = random.randint(1, 4)
    elif previous_recall_rating == "good":
        # If it was good, the interval is medium
        optimal_next_interval = random.randint(7, 15)
    else: # "easy"
        # If it was easy, the interval is long
        optimal_next_interval = random.randint(20, 35)

    data.append({
        "user_id": user_id,
        "subject": subject,
        "time_since_last_revision": time_since_last_revision,
        "previous_recall_rating": previous_recall_rating,
        "optimal_next_interval": optimal_next_interval
    })

# --- Create and Save the Dataset ---
df = pd.DataFrame(data)
df.to_csv("study_data.csv", index=False)

print(f"Successfully generated study_data.csv with {len(df)} records.")
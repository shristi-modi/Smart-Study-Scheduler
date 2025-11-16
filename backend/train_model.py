# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import joblib

# 1. Load the dataset
df = pd.read_csv("study_data.csv")

# 2. Preprocess the data
# Convert categorical variables into dummy/indicator variables (one-hot encoding)
df_processed = pd.get_dummies(df, columns=['subject', 'previous_recall_rating'])

# 3. Define Features (X) and Target (y)
features = [col for col in df_processed.columns if col != 'optimal_next_interval' and col != 'user_id']
X = df_processed[features]
y = df_processed['optimal_next_interval']

# 4. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train the model
# A RandomForestRegressor is a good, general-purpose model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Evaluate the model
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
print(f"Model Mean Absolute Error: {mae:.2f} days")

# 7. Save the trained model
joblib.dump(model, 'study_model.joblib')
# Also save the column names, as the model will expect them in the same order
joblib.dump(features, 'model_features.joblib')

print("Model and features saved successfully.")
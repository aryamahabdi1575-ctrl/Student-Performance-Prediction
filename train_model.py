
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("student-mat.csv", sep=";")

# Select features and target
features = [
    "school", "sex", "age", "studytime",
    "failures", "absences", "G1", "G2"
]

X = df[features]
y = df["G3"]

# Categorical and numerical columns
categorical_features = ["school", "sex"]
numerical_features = [
    "age", "studytime", "failures",
    "absences", "G1", "G2"
]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numerical_features)
    ]
)

# Create model pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200,
        random_state=42
    ))
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

print("MODEL TRAINING SUCCESSFUL!")
print("--------------------------")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 2))

# Save trained model
joblib.dump(model, "student_performance_model.pkl")

# Save evaluation metrics
metrics = {
    "MAE": mae,
    "RMSE": rmse,
    "R2": r2
}

joblib.dump(metrics, "model_metrics.pkl")

print("\nModel saved successfully!")

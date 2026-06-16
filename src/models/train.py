import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load processed data
df = pd.read_csv("data/processed/processed_churn_data.csv")

# For this MVP, let's drop any remaining non-numeric columns
df = df.select_dtypes(include=['number'])

X = df.drop('Churn', axis=1)
y = df['Churn']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Start MLflow tracking
mlflow.set_experiment("churn_prediction_v1")

with mlflow.start_run():
    # Define and train model
    model = RandomForestClassifier(n_estimators=100, max_depth=5)
    model.fit(X_train, y_train)
    
    # Predict and evaluate
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    
    # Log parameters and metrics
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 5)
    mlflow.log_metric("accuracy", acc)
    
    # Save model artifact
    mlflow.sklearn.log_model(model, "churn_model")
    
    print(f"Training complete. Accuracy: {acc}")
    print("Run this command to view the UI: mlflow ui")
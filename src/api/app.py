from fastapi import FastAPI
import mlflow.sklearn
import pandas as pd

app = FastAPI()

# Path verified to your specific MLflow model artifacts
model_path = r"C:\Users\user\Downloads\churn-prediction-mlops\mlruns\1\models\m-2c6dcf349448439f9b19fb483b89fc9e\artifacts"

print(f"Loading model from: {model_path}")
# Load the model into memory once when the API starts
model = mlflow.sklearn.load_model(model_path)

@app.get("/")
async def root():
    """Simple status check to ensure the API is running."""
    return {"status": "online", "message": "Churn Prediction API is ready."}

@app.post("/predict")
async def predict(data: dict):
    """
    Accepts a JSON payload, converts it to a DataFrame, 
    and returns the churn prediction.
    """
    input_df = pd.DataFrame([data])
    prediction = model.predict(input_df)
    
    # Returning the result as a standard JSON response
    return {"churn_prediction": int(prediction[0])}
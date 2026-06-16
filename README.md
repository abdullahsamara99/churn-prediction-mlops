Churn Prediction MLOps Pipeline
This project implements an end-to-end Machine Learning pipeline to predict customer churn, covering everything from data engineering to production deployment.

🚀 Pipeline Overview
This project follows the industry-standard MLOps lifecycle:

Data Engineering: Cleans raw Telco data and encodes categorical features.

Experimentation: Uses MLflow to track training runs, parameters, and model versions.

Deployment: Serves the trained model via a FastAPI REST endpoint.

🛠️ Tech Stack
Language: Python 3.12

ML Library: Scikit-Learn

Tracking: MLflow

API Framework: FastAPI

Version Control: Git & GitHub

📂 Project Structure
Plaintext
churn-prediction-mlops/
├── mlruns/             # MLflow experiment artifacts
├── src/
│   ├── api/            # FastAPI source code
│   ├── models/         # Training scripts
│   └── data/           # Data processing logic
├── requirements.txt    # Project dependencies
└── README.md
🚀 How to Run
1. Setup Environment
Bash
python -m venv .venv
source .venv/bin/activate  # Or .venv\Scripts\activate on Windows
pip install -r requirements.txt
2. Start the API
Run the FastAPI server locally:

Bash
uvicorn src.api.app:app --reload
The API will be available at http://127.0.0.1:8000.

3. Test Prediction
Send a POST request to the /predict endpoint:

Bash
curl -X POST "http://127.0.0.1:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"tenure": 10, "MonthlyCharges": 50.0, "TotalCharges": 500.0}'
📈 MLflow Experiment Tracking
You can view your training metrics and model performance by running:

Bash
mlflow ui
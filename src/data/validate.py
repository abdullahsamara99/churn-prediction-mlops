import pandas as pd
import os

def validate_data(file_path):
    print(f"--- Starting validation for: {file_path} ---")
    
    # Load data
    df = pd.read_csv(file_path)
    
    # 1. Define expectations
    required_columns = ['customerID', 'tenure', 'MonthlyCharges', 'Churn']
    
    # 2. Check for missing columns
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Validation Failed: Missing columns {missing_cols}")
    
    # 3. Check for Nulls in target variable
    if df['Churn'].isnull().any():
        raise ValueError("Validation Failed: 'Churn' column contains null values!")
        
    print("--- Validation Passed: Data is clean and ready for modeling ---")

if __name__ == "__main__":
    # Use the path to your raw file
    DATA_PATH = "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
    validate_data(DATA_PATH)
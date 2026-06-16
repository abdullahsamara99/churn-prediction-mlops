import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder

def process_features(input_path, output_path):
    df = pd.read_csv(input_path)
    
    # Clean TotalCharges
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
    
    # Automatically encode all categorical columns
    le = LabelEncoder()
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = le.fit_transform(df[col])
        
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print("Success: Categorical features encoded.")

if __name__ == "__main__":
    process_features(
        "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv",
        "data/processed/processed_churn_data.csv"
    )
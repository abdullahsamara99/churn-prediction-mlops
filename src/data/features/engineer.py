import pandas as pd
import os
import sys

def process_features(input_path, output_path):
    print(f"DEBUG: Reading from: {input_path}")
    if not os.path.exists(input_path):
        print(f"ERROR: File not found at {input_path}")
        return

    df = pd.read_csv(input_path)
    print(f"DEBUG: Loaded data with {len(df)} rows.")
    
    # Simple processing
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"SUCCESS: Saved to {os.path.abspath(output_path)}")

if __name__ == "__main__":
    process_features(
        input_path="data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv",
        output_path="data/processed/processed_churn_data.csv"
    )
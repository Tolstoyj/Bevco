import pandas as pd
import numpy as np

def verify_dataset(file_path):
    print(f"Loading dataset: {file_path}")
    try:
        df = pd.read_excel(file_path)
    except Exception as e:
        print(f"Error loading Excel file: {e}")
        return

    print(f"Total Rows: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print("-" * 30)

    # 1. Null Value Check
    print("Missing Values Check:")
    missing = df.isnull().sum()
    print(missing[missing > 0])
    if missing.sum() == 0:
        print("No missing values found.")
    print("-" * 30)

    # 2. Data Type Check & Numeric Validation
    numeric_cols = ['Volume (ml)', 'Case Qty', 'Proof', 'Landed Cost', 
                    'Warehouse Price', 'Shop Price']
    
    print("Numeric Validation:")
    for col in numeric_cols:
        if col not in df.columns:
            print(f"Warning: Column '{col}' not found.")
            continue
            
        # Check if column is numeric
        if not pd.api.types.is_numeric_dtype(df[col]):
            print(f"Column '{col}' is NOT numeric. Attempting conversion check...")
            try:
                pd.to_numeric(df[col], errors='raise')
                print(f" -> '{col}' contains valid numeric data (stored as object).")
            except:
                print(f" -> ERROR: '{col}' contains non-numeric data.")
        
        # Check for negative values
        negatives = df[pd.to_numeric(df[col], errors='coerce') < 0]
        if not negatives.empty:
            print(f" -> ERROR: Found {len(negatives)} negative values in '{col}'.")
        else:
            print(f" -> '{col}': No negative values.")
            
    print("-" * 30)

    # 3. Duplicate Check
    duplicates = df[df.duplicated(subset=['Product Code', 'Source File'])]
    print(f"Duplicate Entries (Product Code + Source File): {len(duplicates)}")
    if not duplicates.empty:
        print(duplicates.head())
    print("-" * 30)
    
    # 4. Content Spot Check (Heuristic)
    print("Content Spot Check:")
    # Check if prices look reasonable (e.g., Shop Price > Warehouse Price)
    try:
        price_inversion = df[df['Shop Price'] < df['Warehouse Price']]
        if not price_inversion.empty:
            print(f"WARNING: Found {len(price_inversion)} items where Shop Price < Warehouse Price.")
            print(price_inversion[['Product Code', 'Description', 'Warehouse Price', 'Shop Price']].head())
        else:
            print("Logic Check: All Shop Prices are >= Warehouse Price.")
    except:
        print("Could not compare prices due to type issues.")

if __name__ == "__main__":
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    verify_dataset(os.path.join(base_dir, "data", "PriceList_Dataset.xlsx"))

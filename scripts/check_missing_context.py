import pandas as pd
import os

def check_context():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    df = pd.read_excel(os.path.join(base_dir, "data", "PriceList_Dataset.xlsx"))
    
    # Get indices where Description is NaN
    missing_indices = df[df['Description'].isna()].index
    
    print(f"Total Missing: {len(missing_indices)}")
    
    # Print context for first 10 missing
    for idx in missing_indices[:10]:
        if idx > 0:
            prev_row = df.iloc[idx-1]
            curr_row = df.iloc[idx]
            
            print(f"-- Row {idx} (Missing) --")
            print(f"PREV: {prev_row['Product Code']} | {prev_row['Description']} | Vol: {prev_row['Volume (ml)']}")
            print(f"CURR: {curr_row['Product Code']} | [MISSING]                   | Vol: {curr_row['Volume (ml)']}")
            print("-" * 20)

if __name__ == "__main__":
    check_context()

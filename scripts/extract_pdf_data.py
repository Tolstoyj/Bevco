import pdfplumber
import pandas as pd
import re
import os

def parse_merged_col(value, count):
    if not value:
        return [None] * count
    parts = str(value).split()
    if len(parts) == count:
        return parts
    # Fallback if count doesn't match (e.g. description merged? unlikely for these specific numeric cols)
    # If we have more parts, maybe join some? but these are numeric.
    # If fewer, pad with None?
    if len(parts) > count:
         # Try to align from right for prices?
         return parts[-count:]
    return parts + [None] * (count - len(parts))


def parse_numeric(value):
    if not value:
        return 0.0
    # Remove commas and convert to float
    clean_val = str(value).replace(',', '').strip()
    try:
        return float(clean_val)
    except ValueError:
        return 0.0

def process_pdf(pdf_path):
    print(f"Processing: {pdf_path}")
    data = []
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for table in tables:
                for row in table:
                    # Basic filtering
                    if not row or not row[0]:
                        continue
                    if "Sl.No" in str(row[0]) or "Before Tax" in str(row):
                        continue
                    if "Supplier" in str(row[0]): 
                         continue
                        
                    if len(row) < 8:
                        continue
                        
                    sl_no = row[0]
                    code = row[1]
                    desc = row[2]
                    
                    # Col 3: UOM Bot/ ml CaseProof -> Vol, Case, Proof
                    uom_parts = parse_merged_col(row[3], 3)
                    vol, case, proof = uom_parts[0], uom_parts[1], uom_parts[2]
                    
                    # Col 4: Landed... -> Cost, SpecialFee, ImportFee
                    landed_parts = parse_merged_col(row[4], 3)
                    cost, spec_fee, imp_fee = landed_parts[0], landed_parts[1], landed_parts[2]
                    
                    # Col 5: Cess
                    cess = row[5]
                    
                    # Col 6: Wh Price -> Before, Tax, After
                    wh_parts = parse_merged_col(row[6], 3)
                    wh_before, wh_tax, wh_after = wh_parts[0], wh_parts[1], wh_parts[2]
                    
                    # Col 7: Shop Price -> Before, Tax, After
                    shop_parts = parse_merged_col(row[7], 3)
                    shop_before, shop_tax, shop_after = shop_parts[0], shop_parts[1], shop_parts[2]
                    
                    entry = {
                        "Source File": os.path.basename(pdf_path),
                        "Sl No": sl_no,
                        "Product Code": code,
                        "Description": desc,
                        "Volume (ml)": parse_numeric(vol),
                        "Case Qty": parse_numeric(case),
                        "Proof": parse_numeric(proof),
                        "Landed Cost": parse_numeric(cost),
                        "Special Fee": parse_numeric(spec_fee),
                        "Import Fee": parse_numeric(imp_fee),
                        "Cess": parse_numeric(cess),
                        "Wh Before Tax": parse_numeric(wh_before),
                        "Wh Tax": parse_numeric(wh_tax),
                        "Warehouse Price": parse_numeric(wh_after),
                        "Shop Before Tax": parse_numeric(shop_before),
                        "Shop Tax": parse_numeric(shop_tax),
                        "Shop Price": parse_numeric(shop_after)
                    }
                    data.append(entry)
    return data


def main():
    # Paths relative to project root when running: python scripts/extract_pdf_data.py
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pdf_dir = os.path.join(base_dir, "data", "PriceList")
    all_data = []
    
    # Process both known files (or all PDFs in dir)
    files = [f for f in os.listdir(pdf_dir) if f.endswith(".pdf")]
    
    for f in files:
        path = os.path.join(pdf_dir, f)
        try:
            file_data = process_pdf(path)
            all_data.extend(file_data)
        except Exception as e:
            print(f"Error processing {path}: {e}")

    df = pd.DataFrame(all_data)
    
    # Forward fill missing descriptions (handling "Same as above" logic)
    # Ensure empty strings are treated as NaN for ffill
    df['Description'] = df['Description'].replace(r'^\s*$', None, regex=True)
    df['Description'] = df['Description'].ffill()
    
    output_dir = os.path.join(base_dir, "data")
    output_xlsx = os.path.join(output_dir, "PriceList_Dataset.xlsx")
    output_csv = os.path.join(output_dir, "PriceList_Dataset.csv")
    df.to_excel(output_xlsx, index=False)
    df.to_csv(output_csv, index=False)
    print(f"Dataset generated: {output_xlsx}")
    print(f"Dataset generated: {output_csv}")
    print(f"Total Rows: {len(df)}")
    if not df.empty:
        print("Sample Data:")
        print(df.head())

if __name__ == "__main__":
    main()

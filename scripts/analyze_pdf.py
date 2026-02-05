import pdfplumber
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(base_dir, "data", "PriceList", "PRICE-LIST___01-02-2026_Price-List-of-FMFLFMW-for-Warehouses-and-FL-1-Shops-With-effect-from-01-06-2025-Tender-2025-26-Quoted-Items.pdf")

with pdfplumber.open(pdf_path) as pdf:
    print(f"Total pages: {len(pdf.pages)}")
    first_page = pdf.pages[0]
    print("--- Text (Page 1) ---")
    print(first_page.extract_text())
    print("\n--- Tables (Page 1) ---")
    tables = first_page.extract_tables()
    for i, table in enumerate(tables):
        print(f"Table {i+1}:")
        for row in table[:5]: # Print first 5 rows
            print(row)

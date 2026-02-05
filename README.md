# Bevco Price List Dataset

A Python toolkit to extract and process price list data from **Kerala State Beverages Corporation (KSBC / Bevco)** official price lists. The data is sourced from publicly available PDFs on the Bevco website.

## Data Source

**Official Price List:** [https://bevco.in/price-list-2/](https://bevco.in/price-list-2/)

The dataset includes:
- **IMFL/Beer/Wine** price list (Warehouses & FL-1 Shops) – Tender 2024-25
- **FMFL/FMW** price list (Warehouses & FL-1 Shops) – Tender 2025-26

Data is extracted from PDF price lists published by Kerala State Beverages (M&M) Corporation Ltd. (KSBC). This project is **not affiliated** with KSBC/Bevco and uses only publicly available information.

## Project Structure

```
Bevco/
├── data/
│   ├── PriceList/              # Source PDF price lists
│   ├── PriceList_Dataset.csv   # Extracted dataset (CSV)
│   └── PriceList_Dataset.xlsx  # Extracted dataset (Excel)
├── notebooks/
│   └── EDA_Bevco_PriceList.ipynb   # Comprehensive EDA analysis
├── scripts/
│   ├── extract_pdf_data.py     # Extracts tabular data from PDFs
│   ├── verify_dataset.py       # Validates dataset quality
│   ├── check_missing_context.py # Inspects missing descriptions
│   └── analyze_pdf.py          # Helper to inspect PDF structure
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. **Download price list PDFs** from [bevco.in/price-list-2/](https://bevco.in/price-list-2/) and place them in `data/PriceList/`.

2. **Extract data:**
   ```bash
   python scripts/extract_pdf_data.py
   ```

3. **Verify dataset:**
   ```bash
   python scripts/verify_dataset.py
   ```

4. **Run EDA (Jupyter):**
   ```bash
   jupyter notebook notebooks/EDA_Bevco_PriceList.ipynb
   ```

## License

This project is open source. Use the data responsibly and in accordance with applicable laws. The price list content originates from KSBC; please refer to their website for official and up-to-date information.

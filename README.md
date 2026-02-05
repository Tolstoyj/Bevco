# Bevco Price List Dataset

A Python toolkit to extract and process price list data from **Kerala State Beverages Corporation (KSBC / Bevco)** official price lists. The data is sourced from publicly available PDFs on the Bevco website.

## Data Source

**Official Price List:** [https://bevco.in/price-list-2/](https://bevco.in/price-list-2/)

The dataset includes:
- **IMFL/Beer/Wine** price list (Warehouses & FL-1 Shops) – Tender 2024-25
- **FMFL/FMW** price list (Warehouses & FL-1 Shops) – Tender 2025-26

Data is extracted from PDF price lists published by Kerala State Beverages (M&M) Corporation Ltd. (KSBC). This project is **not affiliated** with KSBC/Bevco and uses only publicly available information.

## Project Structure

| File | Description |
|------|-------------|
| `extract_pdf_data.py` | Extracts tabular data from Bevco PDF price lists into Excel/CSV |
| `verify_dataset.py` | Validates the extracted dataset (nulls, types, duplicates, logic checks) |
| `check_missing_context.py` | Inspects rows with missing descriptions |
| `analyze_pdf.py` | Helper to inspect PDF structure |
| `PriceList/` | Directory for source PDF files |
| `PriceList_Dataset.csv` | Extracted dataset (CSV format) |
| `PriceList_Dataset.xlsx` | Extracted dataset (Excel format) |

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. **Download price list PDFs** from [bevco.in/price-list-2/](https://bevco.in/price-list-2/) and place them in the `PriceList/` folder.

2. **Extract data:**
   ```bash
   python extract_pdf_data.py
   ```

3. **Verify dataset:**
   ```bash
   python verify_dataset.py
   ```

## License

This project is open source. Use the data responsibly and in accordance with applicable laws. The price list content originates from KSBC; please refer to their website for official and up-to-date information.

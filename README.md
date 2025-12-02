# SOW Analysis Project

This tool analyzes Statements of Work (SOWs) and contracts to assess upsell/renewal viability. It scans nested folders for `.pdf` and `.docx` files, extracts text, sends it to OpenAI for structured analysis, and writes results to an Excel file.

## Learning Path: Step-by-Step Scripts

Work through these intermediate scripts to understand the full pipeline:

### Step 1: Text Extraction (`step1_extract_text.py`)
Extract text from PDF and DOCX files in a folder.
```powershell
python step1_extract_text.py
```
- Creates `test_contracts/` folder on first run
- Processes all `.pdf` and `.docx` files
- Outputs extracted text with character counts

### Step 2: AI Analysis (`step2_ai_analysis.py`)
Send text to OpenAI for structured contract analysis.
```powershell
python step2_ai_analysis.py
```
- **Edit `API_KEY` before running**
- Analyzes sample contract text
- Returns structured fields: customer, value, service type, expiration, viability score

### Step 3: Excel Export (`step3_export_excel.py`)
Write analysis results to Excel.
```powershell
python step3_export_excel.py
```
- Creates sample Excel file with mock data
- Uses pandas + openpyxl

### Full Pipeline (`sow_process1.py`)
Complete end-to-end processor combining all steps.

## Setup

1. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Create test files:
   ```powershell
   python create_test_files.py
   ```
   This generates sample DOCX and PDF contracts in `test_contracts/`

3. Run tests:
   ```powershell
   python test_sow_steps.py
   ```

4. For full pipeline, edit configuration in `sow_process1.py`:
   - `API_KEY` (OpenAI key starting with `sk-proj-`)
   - `ROOT_FOLDER_PATH` (path to contracts folder)
   - `AI_MODEL` (`gpt-4o` or `gpt-3.5-turbo`)

## File Structure
```
SOWs/
├── step1_extract_text.py    # Extract text from PDF/DOCX
├── step2_ai_analysis.py      # Send to OpenAI for analysis
├── step3_export_excel.py     # Write results to Excel
├── sow_process1.py           # Full end-to-end pipeline
├── create_test_files.py      # Generate sample contracts
├── test_sow_steps.py         # Unit tests
├── test_contracts/           # Sample contract files
│   ├── Acme_Corp_MSA_2024.docx
│   └── Beta_Services_SOW_2024.pdf
└── requirements.txt
```

## Output
- Step scripts: Console output showing progress
- Full pipeline: `Sales_Viability_Report.xlsx` with analysis for each contract

## Testing with Local vs OneDrive

**Local folder (recommended for testing):**
- Use `test_contracts/` created by `create_test_files.py`
- Fast, no network dependencies
- Great for development and testing

**OneDrive folder (production):**
- Set `ROOT_FOLDER_PATH` to your OneDrive contracts folder
- Example: `C:\Users\YourName\OneDrive\Contracts`
- Works with nested folder structures

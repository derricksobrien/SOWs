# SOW Analysis Project

## Objective

This tool automates the analysis of Statements of Work (SOWs) and contracts to assess renewal/upsell viability. It scans nested folders for `.pdf` and `.docx` files, extracts text content, sends it to OpenAI's API for structured analysis, and exports results to an Excel file for sales teams to review.

**Key Features:**
- Recursive folder scanning for contract files
- Text extraction from PDF and DOCX formats
- AI-powered contract analysis (customer name, value, service type, expiration, viability scoring)
- Structured Excel output for sales operations review
- Modular step-by-step scripts for learning and testing
- Full end-to-end pipeline for production use

---

## Quick Start

### 1. Install Dependencies
```powershell
python -m pip install -r requirements.txt
```

### 2. Set Up API Key
Create a `key.txt` file in the project root with your OpenAI API key:
```
sk-proj-your-actual-api-key-here
```

### 3. Generate Test Files
```powershell
python create_test_files.py
```
This creates sample DOCX and PDF contracts in `test_contracts/` folder.

### 4. Run Tests
```powershell
python smoke_test.py
```
Quick validation that all dependencies are installed correctly.

---

## Learning Path: Step-by-Step Scripts

Work through these intermediate scripts to understand the full pipeline:

### Step 1: Text Extraction (`step1_extract_text.py`)
Extracts text from PDF and DOCX files in a folder.

**Command:**
```powershell
python step1_extract_text.py
```

**What it does:**
- Scans `test_contracts/` folder (or configured path)
- Extracts text from all `.pdf` and `.docx` files
- Displays extracted text and character counts
- Useful for debugging extraction issues

**Output example:**
```
Processing: test_contracts/Acme_Corp_MSA_2024.docx
Extracted 2,150 characters
Text preview: MASTER SERVICES AGREEMENT...
```

---

### Step 2: AI Analysis (`step2_ai_analysis.py`)
Sends contract text to OpenAI for structured analysis.

**Command:**
```powershell
python step2_ai_analysis.py
```

**What it does:**
- Reads API key from `key.txt`
- Analyzes sample contract text using GPT model
- Extracts structured fields: customer name, contract value, service type, expiration date, viability score (1-10), reasoning
- Returns formatted analysis

**Output example:**
```
=== AI ANALYSIS ===
Customer Name: Acme Corporation, Inc.
Total Contract Value: $125,000
Service Type: Consulting
Expiration Date: December 31, 2024
Viability Score: 8/10
Reasoning: High-value consulting contract with strong renewal potential due to multi-year service delivery.
```

---

### Step 3: Excel Export (`step3_export_excel.py`)
Writes analysis results to an Excel file.

**Command:**
```powershell
python step3_export_excel.py
```

**What it does:**
- Creates Excel file with analysis results
- Uses pandas + openpyxl for formatting
- Generates `test_output.xlsx` with sample data
- Ready for sales team review and filtering

**Output file:** `test_output.xlsx`

---

### Full Pipeline (`sow_process1.py`)
Complete end-to-end processor that combines all steps.

**Setup:**
Edit configuration constants at the top of the file (lines 8-18):
```python
API_KEY = "sk-proj-your-key"  # Your OpenAI API key
ROOT_FOLDER_PATH = "C:\\Path\\To\\Contracts"  # Folder with contract files
AI_MODEL = "gpt-4o"  # or "gpt-3.5-turbo"
```

**Command:**
```powershell
python sow_process1.py
```

**Output file:** `Sales_Viability_Report.xlsx` with one row per contract analyzed

---

## Test Files Documentation

### `smoke_test.py`
**Purpose:** Quick dependency validation

**Command:**
```powershell
python smoke_test.py
```

**What it tests:**
- Python version
- All required packages (openai, pandas, docx, pypdf, openpyxl)
- Excel file write capability
- Basic I/O operations

**Use when:** Setting up the project or troubleshooting import errors

---

### `test_sow_steps.py`
**Purpose:** Unit tests for step-by-step scripts

**Command (pytest):**
```powershell
python -m pytest test_sow_steps.py -v
```

**Or run directly:**
```powershell
python test_sow_steps.py
```

**What it tests:**
- `test_extract_from_folder()`: Verifies text extraction from `test_contracts/`
- `test_excel_export()`: Verifies Excel file creation
- File reading/writing operations
- Data validation (extracted text length, file naming, etc.)

**Example output:**
```
test_extract_from_folder PASSED ✓ Extracted 2 files successfully
test_excel_export PASSED ✓ Excel file created
```

**Use when:** Validating that step scripts work correctly after changes

---

### `create_test_files.py`
**Purpose:** Generate sample contract files for testing

**Command:**
```powershell
python create_test_files.py
```

**What it creates:**
- `test_contracts/` folder
- Sample DOCX: `Acme_Corp_MSA_2024.docx` (Master Services Agreement)
- Sample PDF: `Beta_Services_SOW_2024.pdf` (Statement of Work)
- Both with realistic contract content for testing AI analysis

**Sample content includes:**
- Customer names and addresses
- Service descriptions (consulting, SaaS, etc.)
- Contract values ($125,000 - $250,000 range)
- Terms and dates
- Payment schedules

**Use when:** Setting up test data or resetting test files

---

## Configuration

### Environment Variables (Alternative to `key.txt`)
You can use `.env` file instead of `key.txt`:

**`.env.example`:**
```
OPENAI_API_KEY=sk-proj-your-key-here
```

Rename to `.env` and update with your actual key. Scripts will read from this file.

### API Key Security
⚠️ **Important:** Never commit `key.txt` or `.env` to Git
- Both files are in `.gitignore`
- Store API keys in secure credential manager
- Rotate keys regularly
- See `API_KEY_SECURITY.md` for security best practices

---

## File Structure
```
SOWs/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── key.txt                   # Your OpenAI API key (git-ignored)
├── .env.example             # Example environment variables
│
├── Step-by-Step Scripts:
├── step1_extract_text.py     # Extract text from PDF/DOCX
├── step2_ai_analysis.py      # Send to OpenAI for analysis
├── step3_export_excel.py     # Write results to Excel
│
├── Full Pipeline:
├── sow_process1.py           # End-to-end automation
├── sow_with_env.py           # Alternative using .env
├── sow_with_keyfile.py       # Alternative using key.txt
│
├── Testing:
├── smoke_test.py             # Dependency validation
├── test_sow_steps.py         # Unit tests
├── create_test_files.py      # Generate test contracts
│
├── Output Data:
├── test_contracts/           # Sample contract files
│   ├── Acme_Corp_MSA_2024.docx
│   └── Beta_Services_SOW_2024.pdf
├── Sales_Viability_Report.xlsx  # Full pipeline output
└── test_output.xlsx          # Step 3 output
```

---

## Typical Workflow

### Development/Testing
```powershell
# 1. Install dependencies
python -m pip install -r requirements.txt

# 2. Generate test files
python create_test_files.py

# 3. Run smoke test
python smoke_test.py

# 4. Test individual steps
python step1_extract_text.py
python step2_ai_analysis.py
python step3_export_excel.py

# 5. Run unit tests
python -m pytest test_sow_steps.py -v
```

### Production (OneDrive Contracts)
```powershell
# 1. Edit sow_process1.py with your:
#    - API_KEY (or use key.txt)
#    - ROOT_FOLDER_PATH (your OneDrive path)
#    - AI_MODEL (gpt-4o or gpt-3.5-turbo)

# 2. Run full pipeline
python sow_process1.py

# 3. Open Sales_Viability_Report.xlsx in Excel for review
```

---

## Troubleshooting

**"ModuleNotFoundError: No module named 'openai'"**
- Run: `python -m pip install -r requirements.txt`

**"API key not found"**
- Create `key.txt` with your OpenAI API key
- Or create `.env` file with `OPENAI_API_KEY=your-key`

**"No contracts found"**
- Ensure files are `.pdf` or `.docx` (case-insensitive)
- Check folder path in script is correct
- Run `create_test_files.py` to generate sample contracts

**"Excel file not created"**
- Ensure `openpyxl` is installed
- Check file path is writable (not in OneDrive sync conflict)
- Run smoke test to validate Excel capability

---

## Dependencies
- `openai` - OpenAI API client
- `pandas` - Data manipulation and Excel export
- `python-docx` - DOCX file parsing
- `pypdf` - PDF text extraction
- `openpyxl` - Excel file creation
- `python-dotenv` - Environment variable management

See `requirements.txt` for versions.
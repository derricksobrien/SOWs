# Copilot Instructions - SOW Analysis Project

## Project Overview
This is a sales operations automation tool that analyzes Statements of Work (SOWs) and contracts using AI to determine renewal/upsell viability. The script walks through OneDrive folders, extracts text from PDF/DOCX files, and uses OpenAI's API to generate structured sales intelligence.

## Architecture
- **Single-file script**: `sow_process1.py` handles all functionality (extraction → AI analysis → Excel output)
- **Input**: Nested folders containing PDF/DOCX contract files
- **Output**: `Sales_Viability_Report.xlsx` with AI-generated insights per file
- **External dependencies**: OpenAI API for text analysis

## Configuration Pattern
User-editable constants at top of file (lines 8-18):
- `API_KEY`: OpenAI API key (prefix: `sk-proj-`)
- `ROOT_FOLDER_PATH`: Windows path to folder containing contract files
- `AI_MODEL`: Either `"gpt-4o"` or `"gpt-3.5-turbo"`

**Important**: Users must manually edit these values before running - no CLI args or env vars.

## Data Flow
1. `os.walk()` recursively scans `ROOT_FOLDER_PATH` for `.pdf`/`.docx` files
2. Extract text using `pypdf.PdfReader` or `python-docx.Document`
3. Truncate to 15,000 chars (first portion of document contains key contract details)
4. Send to OpenAI with structured prompt requesting: customer name, contract value, service type, expiration date, viability score (1-10), reasoning
5. Collect results in list of dicts → pandas DataFrame → Excel file

## AI Prompt Strategy
The `analyze_with_ai()` function uses:
- **System prompt**: Sets role as "Sales Operations Analyst"
- **User prompt**: Requests 6 specific structured fields from contract text
- **Temperature 0.3**: Low value prioritizes factual extraction over creativity
- Truncation happens client-side before API call to avoid token limit errors

## Error Handling
Functions return error strings (e.g., `"Error reading PDF: {e}"`) rather than raising exceptions. Main loop skips files with:
- Unsupported extensions (not `.pdf`/`.docx`)
- Empty/failed extractions (< 50 chars)
- Print statements indicate skip reasons

## Dependencies
- `openai`: API client for GPT models
- `pandas`: DataFrame creation and Excel export
- `python-docx`: Word document parsing
- `pypdf`: PDF text extraction (note: not PyPDF2)

## Typical Usage
1. Edit configuration constants in script header
2. Run: `python sow_process1.py`
3. Output file created in current working directory: `Sales_Viability_Report.xlsx`
4. Monitor console for per-file progress and final count

## File Processing Conventions
- Only `.docx` and `.pdf` extensions processed (case-insensitive check)
- Files skipped if extracted text < 50 characters
- Full file paths preserved in output for traceability
- No intermediate files created - all results accumulated in memory

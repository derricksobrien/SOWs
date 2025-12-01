# SOW Analysis Project

This tool analyzes Statements of Work (SOWs) and contracts to assess upsell/renewal viability. It scans nested folders for `.pdf` and `.docx` files, extracts text, sends it to OpenAI for structured analysis, and writes results to an Excel file.

## Quick Start
1. Edit configuration at the top of `sow_process1.py`:
   - `API_KEY` (OpenAI key starting with `sk-proj-`)
   - `ROOT_FOLDER_PATH` (path to contracts folder)
   - `AI_MODEL` (`gpt-4o` or `gpt-3.5-turbo`)
2. Install dependencies:
   ```powershell
   C:/Users/derri/AppData/Local/Python/pythoncore-3.14-64/python.exe -m pip install -r requirements.txt
   ```
3. Run the processor:
   ```powershell
   C:/Users/derri/AppData/Local/Python/pythoncore-3.14-64/python.exe sow_process1.py
   ```

## Output
- Creates `Sales_Viability_Report.xlsx` in the working directory
- Includes file name, folder path, and AI analysis summary for each processed document

## Notes
- Only `.docx` and `.pdf` are processed
- Skips files with < 50 extracted characters
- Uses `pypdf` (not PyPDF2) and `python-docx`
- Excel writing uses pandas with `openpyxl`

## Smoke Test
Basic import and Excel write test:
```powershell
C:/Users/derri/AppData/Local/Python/pythoncore-3.14-64/python.exe - << 'PY'
import pandas as pd, tempfile, os
print('pandas:', pd.__version__)
df = pd.DataFrame({'A':[1,2],'B':['x','y']})
tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
try:
    df.to_excel(tmp.name, index=False)
    print('Excel write OK:', os.path.basename(tmp.name))
finally:
    os.unlink(tmp.name)
PY
```

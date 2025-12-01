
import sys
print('Python:', sys.version)

import openai
import pandas as pd
import docx
import pypdf
import openpyxl

import tempfile, os
df = pd.DataFrame({'A':[1,2], 'B':['x','y']})
tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
try:
    df.to_excel(tmp.name, index=False)
    print('Excel write OK:', os.path.basename(tmp.name))
finally:
    os.unlink(tmp.name)

print('All imports OK')
# PY
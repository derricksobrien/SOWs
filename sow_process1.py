import os
import pandas as pd
from docx import Document
from pypdf import PdfReader
from openai import OpenAI

# ==========================================
# CONFIGURATION SECTION (EDIT THIS)
# ==========================================

# 1. API SETUP
# Get your key from: https://platform.openai.com/api-keys
# Set your OpenAI API key as an environment variable before running:
#   Windows: set OPENAI_API_KEY=sk-proj-xxxx...
#   Mac/Linux: export OPENAI_API_KEY=sk-proj-xxxx...
API_KEY = os.environ.get("OPENAI_API_KEY")
if not API_KEY:
    raise ValueError("OpenAI API key not found. Please set the OPENAI_API_KEY environment variable.")
# See API_KEY_SECURITY.md for secure methods (use .env file or key.txt)
API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" 

# 2. FOLDER SETUP
# The path to your local OneDrive folder containing the sub-folders
ROOT_FOLDER_PATH = r"C:\Users\YourName\OneDrive\Clients\Contracts"

# 3. AI CONFIGURATION
# You can use "gpt-4o" (smarter/more expensive) or "gpt-3.5-turbo" (faster/cheaper)
AI_MODEL = "gpt-4o"

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def extract_text_from_docx(file_path):
    """Reads a Word document and returns the text."""
    try:
        doc = Document(file_path)
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
        return "\n".join(full_text)
    except Exception as e:
        return f"Error reading DOCX: {e}"

def extract_text_from_pdf(file_path):
    """Reads a PDF document and returns the text."""
    try:
        reader = PdfReader(file_path)
        full_text = []
        for page in reader.pages:
            full_text.append(page.extract_text())
        return "\n".join(full_text)
    except Exception as e:
        return f"Error reading PDF: {e}"

def analyze_with_ai(client, text_content):
    """Sends text to AI for sales viability analysis."""
    
    # We truncate text to 15,000 characters to avoid hitting token limits
    # SOWs can be long; usually the first few pages contain the critical info.
    truncated_text = text_content[:15000]

    system_prompt = """
    You are an expert Sales Operations Analyst. 
    Your goal is to extract structured data from SOWs and Agreements to determine if they are viable for upsell or renewal.
    """

    user_prompt = f"""
    Analyze the following contract/SOW text:
    
    --- START OF DOCUMENT ---
    {truncated_text}
    --- END OF DOCUMENT ---

    Please extract and analyze the following. Be concise:
    1. Customer Name: (Extract the legal entity name)
    2. Total Contract Value: (Look for currency amounts, e.g., $50,000)
    3. Service Type: (e.g., Consulting, SaaS, Maintenance)
    4. Expiration/Delivery Date: (When does this contract end?)
    5. Viability Score (1-10): (10 = Highly viable for upsell/renewal, 1 = Dead lead)
    6. Reasoning: (One sentence explaining the score)

    Format the output as a simple summary.
    """

    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3, # Low temperature for more factual/consistent answers
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI Processing Error: {e}"

# ==========================================
# MAIN EXECUTION LOOP
# ==========================================

if __name__ == "__main__":
    # Initialize OpenAI Client
    client = OpenAI(api_key=API_KEY)
    
    # List to store our data before saving to Excel
    results_data = []

    print(f"Starting scan in: {ROOT_FOLDER_PATH}")

    # Walk through the folder system
    for dirpath, dirnames, filenames in os.walk(ROOT_FOLDER_PATH):
        for filename in filenames:
            
            file_path = os.path.join(dirpath, filename)
            file_ext = filename.lower().split('.')[-1]
            
            extracted_text = ""
            
            # check extension and extract accordingly
            if file_ext == 'docx':
                print(f"Reading Word Doc: {filename}...")
                extracted_text = extract_text_from_docx(file_path)
            elif file_ext == 'pdf':
                print(f"Reading PDF: {filename}...")
                extracted_text = extract_text_from_pdf(file_path)
            else:
                continue # Skip files that aren't pdf or docx

            # Only process if we actually got text (skip empty files or errors)
            if extracted_text and len(extracted_text) > 50:
                print(f" -> Sending to AI...")
                analysis = analyze_with_ai(client, extracted_text)
                
                # Append to our results list
                results_data.append({
                    "File Name": filename,
                    "Folder Path": dirpath,
                    "AI Analysis": analysis
                })
            else:
                print(f" -> Skipped (No text found or file empty)")

    # ==========================================
    # SAVE RESULTS
    # ==========================================
    
    if results_data:
        df = pd.DataFrame(results_data)
        output_filename = "Sales_Viability_Report.xlsx"
        df.to_excel(output_filename, index=False)
        print(f"\nSUCCESS: Processed {len(results_data)} files.")
        print(f"Report saved to: {os.path.abspath(output_filename)}")
    else:
        print("\nNo valid files were found or processed.")
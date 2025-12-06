"""
Method 2: Reading API key from a separate file
Simple approach - just read the key from a .txt file that's gitignored.
"""
import os
from openai import OpenAI
import pandas as pd
from docx import Document
from pypdf import PdfReader

def load_api_key(filename="C:\\keys\\key.txt"):
    """Load API key from a text file."""
    if not os.path.exists(filename):
        raise FileNotFoundError(
            f"{filename} not found.\n"
            f"Create a file named '{filename}' with your OpenAI API key on the first line."
        )
    
    with open(filename, 'r') as f:
        key = f.read().strip()
    
    if not key or key.startswith('sk-proj-your'):
        raise ValueError(f"Invalid API key in {filename}")
    
    return key

# Configuration
API_KEY = load_api_key("key.txt")  # Read from key.txt (gitignored)
ROOT_FOLDER_PATH = r"test_contracts"
AI_MODEL = "gpt-4o"

# Rest of the implementation...
def extract_text_from_docx(file_path):
    try:
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        return f"Error reading DOCX: {e}"

def extract_text_from_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        return "\n".join([page.extract_text() for page in reader.pages])
    except Exception as e:
        return f"Error reading PDF: {e}"

def analyze_with_ai(client, text_content):
    truncated_text = text_content[:15000]
    system_prompt = "You are an expert Sales Operations Analyst."
    user_prompt = f"""
    Analyze the following contract/SOW text:
    
    --- START OF DOCUMENT ---
    {truncated_text}
    --- END OF DOCUMENT ---

    Extract: Customer Name, Contract Value, Service Type, Expiration Date, 
    Viability Score (1-10), and Reasoning.
    """

    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI Processing Error: {e}"

if __name__ == "__main__":
    client = OpenAI(api_key=API_KEY)
    results_data = []

    print(f"Starting scan in: {ROOT_FOLDER_PATH}")

    for dirpath, dirnames, filenames in os.walk(ROOT_FOLDER_PATH):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            file_ext = filename.lower().split('.')[-1]
            
            extracted_text = ""
            if file_ext == 'docx':
                print(f"Reading Word Doc: {filename}...")
                extracted_text = extract_text_from_docx(file_path)
            elif file_ext == 'pdf':
                print(f"Reading PDF: {filename}...")
                extracted_text = extract_text_from_pdf(file_path)
            else:
                continue

            if extracted_text and len(extracted_text) > 50:
                print(f" -> Sending to AI...")
                analysis = analyze_with_ai(client, extracted_text)
                results_data.append({
                    "File Name": filename,
                    "Folder Path": dirpath,
                    "AI Analysis": analysis
                })
            else:
                print(f" -> Skipped (No text found or file empty)")

    if results_data:
        df = pd.DataFrame(results_data)
        output_filename = "Sales_Viability_Report.xlsx"
        df.to_excel(output_filename, index=False)
        print(f"\nSUCCESS: Processed {len(results_data)} files.")
        print(f"Report saved to: {os.path.abspath(output_filename)}")
    else:
        print("\nNo valid files were found or processed.")

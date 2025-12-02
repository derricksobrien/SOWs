"""
Step 1: Text Extraction
Extract text from PDF and DOCX files in a folder.
"""
import os
from docx import Document
from pypdf import PdfReader

def extract_text_from_docx(file_path):
    """Extract text from a Word document."""
    try:
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        return f"Error reading DOCX: {e}"

def extract_text_from_pdf(file_path):
    """Extract text from a PDF document."""
    try:
        reader = PdfReader(file_path)
        return "\n".join([page.extract_text() for page in reader.pages])
    except Exception as e:
        return f"Error reading PDF: {e}"

def extract_from_folder(folder_path):
    """
    Walk through a folder and extract text from all PDF/DOCX files.
    Returns: list of dicts with filename, path, and extracted text.
    """
    results = []
    
    for dirpath, dirnames, filenames in os.walk(folder_path):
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
            
            # Only include if we got meaningful text
            if extracted_text and len(extracted_text) > 50:
                results.append({
                    'filename': filename,
                    'path': dirpath,
                    'full_path': file_path,
                    'text': extracted_text,
                    'text_length': len(extracted_text)
                })
                print(f"  -> Extracted {len(extracted_text)} characters")
            else:
                print(f"  -> Skipped (empty or error)")
    
    return results

if __name__ == "__main__":
    # Test with local test_contracts folder
    test_folder = os.path.join(os.getcwd(), "test_contracts")
    
    if not os.path.exists(test_folder):
        print(f"Creating test folder: {test_folder}")
        os.makedirs(test_folder)
        print("Please add some PDF or DOCX files to test_contracts/ and run again.")
    else:
        results = extract_from_folder(test_folder)
        print(f"\n=== SUMMARY ===")
        print(f"Processed {len(results)} files")
        for r in results:
            print(f"  - {r['filename']}: {r['text_length']} chars")

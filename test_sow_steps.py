"""
Unit tests for the step-by-step SOW processing scripts.
Run with: python -m pytest test_sow_steps.py -v
"""
import os
import sys
from step1_extract_text import extract_text_from_docx, extract_text_from_pdf, extract_from_folder
from step3_export_excel import export_to_excel

def test_extract_from_folder():
    """Test that we can extract text from test_contracts folder."""
    test_folder = os.path.join(os.getcwd(), "test_contracts")
    
    if not os.path.exists(test_folder):
        print("SKIP: test_contracts folder not found. Run create_test_files.py first.")
        return
    
    results = extract_from_folder(test_folder)
    
    assert len(results) > 0, "Should extract at least one file"
    
    for r in results:
        assert 'filename' in r
        assert 'text' in r
        assert 'text_length' in r
        assert r['text_length'] > 50, f"{r['filename']} should have meaningful text"
    
    print(f"✓ Extracted {len(results)} files successfully")

def test_excel_export():
    """Test that we can create an Excel file from sample data."""
    sample_data = [
        {
            "File Name": "test.pdf",
            "Analysis": "Sample analysis"
        }
    ]
    
    output_file = "test_output.xlsx"
    result = export_to_excel(sample_data, output_file)
    
    assert result is not None, "Export should return a file path"
    assert os.path.exists(output_file), "Excel file should be created"
    
    # Clean up
    if os.path.exists(output_file):
        os.remove(output_file)
    
    print("✓ Excel export works correctly")

def test_text_extraction_functions():
    """Test individual extraction functions with test files."""
    test_folder = os.path.join(os.getcwd(), "test_contracts")
    
    if not os.path.exists(test_folder):
        print("SKIP: test_contracts folder not found.")
        return
    
    # Find a DOCX file
    for filename in os.listdir(test_folder):
        if filename.endswith('.docx'):
            docx_path = os.path.join(test_folder, filename)
            text = extract_text_from_docx(docx_path)
            assert len(text) > 0, "DOCX extraction should return text"
            assert "Error" not in text, "Should not have extraction errors"
            print(f"✓ DOCX extraction works ({len(text)} chars from {filename})")
            break
    
    # Find a PDF file
    for filename in os.listdir(test_folder):
        if filename.endswith('.pdf'):
            pdf_path = os.path.join(test_folder, filename)
            text = extract_text_from_pdf(pdf_path)
            assert len(text) > 0, "PDF extraction should return text"
            assert "Error" not in text, "Should not have extraction errors"
            print(f"✓ PDF extraction works ({len(text)} chars from {filename})")
            break

if __name__ == "__main__":
    print("Running SOW processing tests...\n")
    
    try:
        test_text_extraction_functions()
        test_extract_from_folder()
        test_excel_export()
        print("\n✓ All tests passed!")
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)

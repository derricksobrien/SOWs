from docx import Document
from pypdf import PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os

def create_sample_docx():
    """Create a sample contract DOCX file."""
    doc = Document()
    
    doc.add_heading('MASTER SERVICES AGREEMENT', 0)
    doc.add_paragraph()
    
    doc.add_paragraph('This Agreement is entered into on January 15, 2024, between:')
    doc.add_paragraph()
    
    doc.add_heading('Parties', level=1)
    doc.add_paragraph('Client: Acme Corporation, Inc.')
    doc.add_paragraph('Address: 123 Business Street, New York, NY 10001')
    doc.add_paragraph()
    doc.add_paragraph('Provider: Tech Solutions LLC')
    doc.add_paragraph('Address: 456 Tech Avenue, San Francisco, CA 94102')
    doc.add_paragraph()
    
    doc.add_heading('1. SCOPE OF SERVICES', level=1)
    doc.add_paragraph('Provider will deliver cloud infrastructure consulting services including:')
    doc.add_paragraph('• AWS architecture design and implementation')
    doc.add_paragraph('• Security audit and compliance review')
    doc.add_paragraph('• Performance optimization and monitoring setup')
    doc.add_paragraph('• Team training and knowledge transfer')
    doc.add_paragraph()
    
    doc.add_heading('2. TERM', level=1)
    doc.add_paragraph('This agreement is valid from January 15, 2024 through December 31, 2024.')
    doc.add_paragraph('Either party may terminate with 30 days written notice.')
    doc.add_paragraph()
    
    doc.add_heading('3. COMPENSATION', level=1)
    doc.add_paragraph('Total contract value: $125,000 USD')
    doc.add_paragraph('Payment schedule: Quarterly installments of $31,250')
    doc.add_paragraph('Due dates: March 31, June 30, September 30, December 31, 2024')
    doc.add_paragraph()
    
    doc.add_heading('4. DELIVERABLES', level=1)
    doc.add_paragraph('• Monthly status reports and progress updates')
    doc.add_paragraph('• Quarterly security and compliance reviews')
    doc.add_paragraph('• Final architecture documentation and runbooks')
    doc.add_paragraph('• Training materials and recorded sessions')
    
    output_path = os.path.join('test_contracts', 'Acme_Corp_MSA_2024.docx')
    doc.save(output_path)
    print(f"Created: {output_path}")
    return output_path

def create_sample_pdf():
    """Create a sample contract PDF using reportlab."""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
    except ImportError:
        print("reportlab not installed. Install with: pip install reportlab")
        return None
    
    output_path = os.path.join('test_contracts', 'Beta_Services_SOW_2024.pdf')
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, height - 100, "STATEMENT OF WORK")
    
    # Content
    c.setFont("Helvetica", 11)
    y = height - 140
    
    lines = [
        "Effective Date: March 1, 2024",
        "",
        "Client: Beta Services LLC",
        "Address: 789 Enterprise Blvd, Austin, TX 78701",
        "",
        "Vendor: Cloud Platform Solutions Inc.",
        "",
        "PROJECT OVERVIEW",
        "This Statement of Work outlines the SaaS licensing agreement for Beta Services LLC",
        "to utilize the CloudPlatform Enterprise suite.",
        "",
        "SERVICES PROVIDED",
        "• Enterprise SaaS platform access (up to 50 users)",
        "• 24/7 technical support and monitoring",
        "• Quarterly business reviews and optimization sessions",
        "• Data backup and disaster recovery services",
        "",
        "CONTRACT TERM",
        "Start Date: March 1, 2024",
        "End Date: February 28, 2025",
        "Annual contract with option to renew",
        "",
        "FINANCIAL TERMS",
        "Annual License Fee: $45,000 USD",
        "Payment Terms: Net 30 from invoice date",
        "Billed: Annually in advance",
        "",
        "SUPPORT & MAINTENANCE",
        "Included in annual fee:",
        "• Standard software updates and patches",
        "• Email and phone support during business hours",
        "• Online knowledge base access",
        "",
    ]
    
    for line in lines:
        if y < 100:  # New page if needed
            c.showPage()
            c.setFont("Helvetica", 11)
            y = height - 100
        
        if line.startswith("•"):
            c.drawString(120, y, line)
        elif line.isupper() and line:
            c.setFont("Helvetica-Bold", 11)
            c.drawString(100, y, line)
            c.setFont("Helvetica", 11)
        else:
            c.drawString(100, y, line)
        
        y -= 15
    
    c.save()
    print(f"Created: {output_path}")
    return output_path

if __name__ == "__main__":
    # Create test_contracts directory if it doesn't exist
    os.makedirs('test_contracts', exist_ok=True)
    
    print("Creating sample contract files for testing...")
    print()
    
    create_sample_docx()
    create_sample_pdf()
    
    print()
    print("Sample files created successfully!")
    print("You can now run step1_extract_text.py to test extraction.")

"""
Step 3: Excel Export
Take analysis results and write to Excel file.
"""
import pandas as pd
import os

def export_to_excel(results_data, output_filename="Analysis_Report.xlsx"):
    """
    Export analysis results to Excel.
    
    Args:
        results_data: List of dicts with keys like filename, path, analysis, etc.
        output_filename: Name of output Excel file
    
    Returns:
        Full path to created file
    """
    if not results_data:
        print("No data to export.")
        return None
    
    df = pd.DataFrame(results_data)
    output_path = os.path.abspath(output_filename)
    
    try:
        df.to_excel(output_path, index=False)
        print(f"Successfully exported {len(results_data)} records to: {output_path}")
        return output_path
    except Exception as e:
        print(f"Error exporting to Excel: {e}")
        return None

if __name__ == "__main__":
    # Test with sample data
    sample_data = [
        {
            "File Name": "Acme_Corp_MSA_2024.pdf",
            "Folder Path": "C:\\Contracts\\2024",
            "Customer": "Acme Corporation",
            "Contract Value": "$125,000",
            "Service Type": "Cloud Consulting",
            "Expiration": "2024-12-31",
            "Viability Score": 8,
            "AI Analysis": "Customer: Acme Corporation\nValue: $125,000\nType: Cloud Consulting\nExpires: 2024-12-31\nScore: 8/10\nReasoning: Active engagement with significant contract value and upcoming renewal opportunity."
        },
        {
            "File Name": "Beta_Services_SOW.docx",
            "Folder Path": "C:\\Contracts\\2024",
            "Customer": "Beta Services LLC",
            "Contract Value": "$45,000",
            "Service Type": "SaaS License",
            "Expiration": "2024-06-30",
            "Viability Score": 6,
            "AI Analysis": "Customer: Beta Services LLC\nValue: $45,000\nType: SaaS License\nExpires: 2024-06-30\nScore: 6/10\nReasoning: Mid-sized contract with moderate renewal potential, expires mid-year."
        }
    ]
    
    print("Creating sample Excel export...")
    result = export_to_excel(sample_data, "Test_Export.xlsx")
    
    if result:
        print(f"\nTest file created successfully!")
        print(f"Open it to verify: {result}")

"""
Step 2: AI Analysis
Send extracted text to OpenAI for structured analysis.
"""
from openai import OpenAI

def analyze_contract_text(client, text_content, model="gpt-4o"):
    """
    Send contract text to AI for analysis.
    Returns structured data about the contract.
    """
    # Truncate to avoid token limits
    truncated_text = text_content[:15000]
    
    system_prompt = """
    You are an expert Sales Operations Analyst. 
    Extract structured data from SOWs and Agreements to determine viability for upsell or renewal.
    """
    
    user_prompt = f"""
    Analyze the following contract/SOW text:
    
    --- START OF DOCUMENT ---
    {truncated_text}
    --- END OF DOCUMENT ---

    Extract and analyze the following (be concise):
    1. Customer Name: (Extract the legal entity name)
    2. Total Contract Value: (Look for currency amounts, e.g., $50,000)
    3. Service Type: (e.g., Consulting, SaaS, Maintenance)
    4. Expiration/Delivery Date: (When does this contract end?)
    5. Viability Score (1-10): (10 = Highly viable for upsell/renewal, 1 = Dead lead)
    6. Reasoning: (One sentence explaining the score)
    7. Contact Information: (Extract any email addresses, phone numbers, or names of key contacts if present)

    Format the output as a simple summary.
    """
    
    try:
        response = client.chat.completions.create(
            model=model,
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
    # Load API key from file
    try:
        with open("key.txt", "r") as f:
            API_KEY = f.read().strip()
    except FileNotFoundError:
        print("Error: key.txt not found. Please create it with your OpenAI API key.")
        exit(1)
    
    if not API_KEY or "xxxxxxxx" in API_KEY:
        print("Please add your valid OpenAI API key to key.txt.")
    else:
        client = OpenAI(api_key=API_KEY)
        
        # Sample contract text for testing
        sample_text = """
        MASTER SERVICES AGREEMENT
        
        This Agreement is entered into on January 15, 2024, between:
        
        Client: Acme Corporation, Inc.
        Address: 123 Business St, New York, NY 10001
        Contact: John Smith, john.smith@acme.com, (555) 123-4567
        
        Provider: Tech Solutions LLC
        
        1. SCOPE OF SERVICES
        Provider will deliver cloud infrastructure consulting services including:
        - AWS architecture design
        - Security audit and compliance
        - Performance optimization
        
        2. TERM
        This agreement is valid from January 15, 2024 through December 31, 2024.
        
        3. COMPENSATION
        Total contract value: $125,000 USD
        Payment schedule: Quarterly installments of $31,250
        
        4. DELIVERABLES
        - Monthly status reports
        - Quarterly security reviews
        - Final architecture documentation
        """
        
        print("Analyzing sample contract text...")
        result = analyze_contract_text(client, sample_text)
        print("\n=== AI ANALYSIS ===")
        print(result)

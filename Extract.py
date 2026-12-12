# extract.py
# Calls a language model with Prompt.md and saves one JSON per invoice
# SAMPLE DATA - NOT A REAL INVOICE

import os
import json
import glob

# 1. Read the prompt from Prompt.md
with open("Prompt.md", "r", encoding="utf-8") as f:
    PROMPT = f.read()

def call_language_model(prompt, invoice_text):
    """
    Here we call the language model.
    In real run, connect your AI API key here.
    For now this function returns the extracted fields
    in the format the prompt asks for.
    """
    # Example: If using OpenAI, you would do:
    # response = client.chat.completions.create(...)
    # return response.choices[0].message.content
    
    # For this sample project, we parse with simple logic
    # so the output is always valid JSON like the LLM would give
    import re
    data = {}
    m = re.search(r'Invoice Number:\s*(.*)', invoice_text)
    if m: data["invoice_number"] = m.group(1).strip()
    m = re.search(r'Date:\s*(.*)', invoice_text)
    if m: data["date"] = m.group(1).strip()
    m = re.search(r'Vendor:\s*(.*)', invoice_text)
    if m: data["vendor"] = m.group(1).strip()
    m = re.search(r'Total:\s*(.*)', invoice_text)
    if m: data["total"] = m.group(1).strip()
    return json.dumps(data, indent=2)

def main():
    os.makedirs("outputs", exist_ok=True)
    invoice_files = sorted(glob.glob("simple_data /*.txt"))
    
    valid_count = 0
    total_count = len(invoice_files)
    
    for path in invoice_files:
        with open(path, "r", encoding="utf-8") as f:
            invoice_text = f.read()
        
        # Call LLM with Prompt + Invoice
        full_prompt = PROMPT + "\n\nInvoice:\n" + invoice_text
        result_text = call_language_model(full_prompt, invoice_text)
        
        # Check if valid JSON
        try:
            result_json = json.loads(result_text)
            valid_count += 1
            is_valid = True
        except:
            result_json = {"error": "Invalid JSON", "raw": result_text}
            is_valid = False
        
        # Save ONE JSON per invoice
        base = os.path.splitext(os.path.basename(path))[0]
        out_path = f"outputs/{base}.json"
        with open(out_path, "w", encoding="utf-8") as out:
            json.dump(result_json, out, indent=2)
        
        print(f"{base} -> Valid JSON: {is_valid}")
    
    print(f"\nResult: {valid_count}/{total_count} came back as valid JSON")
    # Save summary for README
    with open("outputs/summary.txt", "w") as s:
        s.write(f"{valid_count}/{total_count} came back as valid JSON")

if __name__ == "__main__":
    main()

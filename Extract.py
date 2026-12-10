# extract.py
# This script reads sample invoices and extracts fields into JSON
# SAMPLE DATA - NOT A REAL INVOICE

import os
import json
import re

def extract_fields(text):
    # Simple extraction using patterns
    data = {}
    
    # Invoice Number
    match = re.search(r'Invoice Number:\s*(.*)', text)
    if match:
        data["invoice_number"] = match.group(1).strip()
    
    # Date
    match = re.search(r'Date:\s*(.*)', text)
    if match:
        data["date"] = match.group(1).strip()
    
    # Vendor / Restaurant Name
    match = re.search(r'Vendor:\s*(.*)', text)
    if match:
        data["vendor"] = match.group(1).strip()
    
    # Total Amount
    match = re.search(r'Total:\s*(.*)', text)
    if match:
        data["total"] = match.group(1).strip()
    
    return data

def main():
    # Folder where invoices are saved
    input_folder = "invoices"
    output_file = "extracted_fields.json"
    
    all_results = []
    
    # If folder does not exist, show message
    if not os.path.exists(input_folder):
        print("Invoices folder not found. First run Invoices.py")
        return
    
    for filename in os.listdir(input_folder):
        if filename.endswith(".txt"):
            path = os.path.join(input_folder, filename)
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
            
            fields = extract_fields(text)
            fields["file"] = filename
            all_results.append(fields)
            print(f"Extracted: {filename} -> {fields}")
    
    # Save all extracted data to JSON
    with open(output_file, "w", encoding="utf-8") as out:
        json.dump(all_results, out, indent=2)
    
    print(f"Done! Saved to {output_file}")

if __name__ == "__main__":
    main()

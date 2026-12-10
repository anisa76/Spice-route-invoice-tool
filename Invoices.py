import json, random, os
from datetime import date, timedelta

suppliers = ["Fresh Foods Supplier", "Spice World Traders", "Green Valley Farms", "City Dairy Supply", "Pak Meat Distributors"]
items_list = [("Chicken Biryani Masala", 850), ("Basmati Rice 10kg", 2800), ("Tomatoes 5kg", 650), ("Cooking Oil 5L", 3200), ("Onions 10kg", 900)]

os.makedirs("sample_data", exist_ok=True)
expected = {}

for i in range(1, 21):
    supplier = random.choice(suppliers)
    inv_no = f"INV-{1000+i}"
    inv_date = str(date(2026, 11, 1) + timedelta(days=i))
    items = random.sample(items_list, 3)
    lines = []
    subtotal = 0
    for name, price in items:
        qty = random.randint(1, 3)
        total = price * qty
        subtotal += total
        lines.append({"item": name, "quantity": qty, "unit_price": price, "total": total})
    tax = round(subtotal * 0.05, 2)
    total_amount = round(subtotal + tax, 2)

    text = f"SAMPLE DATA - NOT A REAL INVOICE\nSupplier: {supplier}\nInvoice Number: {inv_no}\nDate: {inv_date}\n"
    for l in lines:
        text += f"{l['item']} - Qty: {l['quantity']} x {l['unit_price']} = {l['total']}\n"
    text += f"Subtotal: {subtotal}\nTax (5%): {tax}\nTotal: {total_amount}\n"

    with open(f"sample_data/invoice_{i:02d}.txt", "w") as f:
        f.write(text)

    expected[f"invoice_{i:02d}.txt"] = {
        "supplier_name": supplier,
        "invoice_number": inv_no,
        "date": inv_date,
        "line_items": lines,
        "subtotal": subtotal,
        "tax": tax,
        "total": total_amount
    }

with open("sample_data/expected_fields.json", "w") as f:
    json.dump(expected, f, indent=2)

print("20 sample invoices created!")

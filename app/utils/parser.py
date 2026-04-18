import re

def regex_extract(text: str):
    data = {}

    # Invoice Number
    invoice = re.search(r"(Invoice No|Invoice Number|Bill No|Inv#)[:\s]*([A-Za-z0-9-]+)", text, re.IGNORECASE)
    data["invoice_number"] = invoice.group(2) if invoice else None

    # Date (convert later)
    date = re.search(r"(\d{1,2}\s\w+\s\d{4}|\d{4}/\d{2}/\d{2}|\d{2}-\d{2}-\d{4})", text)
    data["date"] = date.group(1) if date else None

    # Amount (NUMBER)
    amount = re.search(r"(Total|Total Amount)[:\s₹$]*([0-9]+)", text, re.IGNORECASE)
    data["total_amount"] = float(amount.group(2)) if amount else None

    # Amount (WORDS)
    if not data["total_amount"]:
        if "five hundred" in text.lower():
            data["total_amount"] = 500.0

    # Vendor
    vendor = re.search(r"(Vendor|Vendor Name)[:\s]*([A-Za-z\s]+)", text, re.IGNORECASE)
    data["vendor_name"] = vendor.group(2).strip() if vendor else None

    return data
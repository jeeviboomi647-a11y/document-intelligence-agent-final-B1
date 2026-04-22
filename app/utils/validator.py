import re
from datetime import datetime


def normalize_date(date_str):
    try:
        for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%d %B %Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(date_str, fmt).strftime("%d/%m/%Y")
            except:
                continue
    except:
        pass
    return date_str


def normalize_amount(amount):
    try:
        amount = re.sub(r"[^\d.]", "", str(amount))
        return float(amount)
    except:
        return None


def validate_output(result):
    fields = result.get("extracted_fields", {})

    # Normalize values
    if fields.get("date"):
        fields["date"] = normalize_date(fields["date"])

    if fields.get("total_amount") is not None:
        fields["total_amount"] = normalize_amount(fields["total_amount"])

    # Ensure all keys exist
    required_fields = ["invoice_number", "date", "vendor_name", "total_amount"]

    for key in required_fields:
        fields.setdefault(key, None)

    # Convert empty string → None
    for key, value in fields.items():
        if isinstance(value, str) and value.strip() == "":
            fields[key] = None

    # Convert AI placeholder text → None (ONLY text fields)
    text_fields = ["invoice_number", "date", "vendor_name"]

    missing_keywords = [
        "not provided",
        "not specified",
        "not available",
        "not mentioned",
        "unspecified",
        "n/a",
        "none",
        "null"
    ]

    for key in text_fields:
        value = fields.get(key)
        if isinstance(value, str):
            val = value.lower().strip()
            if any(keyword in val for keyword in missing_keywords):
                fields[key] = None

    # Missing fields
    missing = [k for k, v in fields.items() if v is None]
    result["missing_fields"] = missing

    # Confidence calculation
    total = len(required_fields)
    filled = total - len(missing)
    result["confidence"] = round(filled / total, 2) if total else 0.0

    # Ensure document_type
    result.setdefault("document_type", "invoice")

    return result
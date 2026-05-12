
import re
from datetime import datetime
from app.utils.text_to_number import word_to_number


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
        cleaned = re.sub(r"[^\d.]", "", str(amount))
        if cleaned:
            return float(cleaned)
        word_result = word_to_number(str(amount))
        if word_result:
            return float(word_result)
    except:
        return None
    return None


def validate_output(result):
    fields = result.get("extracted_fields", {})

    if fields.get("date"):
        fields["date"] = normalize_date(fields["date"])

    if fields.get("total_amount") is not None:
        fields["total_amount"] = normalize_amount(fields["total_amount"])

    required_fields = ["invoice_number", "date", "vendor_name", "total_amount"]

    for key in required_fields:
        fields.setdefault(key, None)

    for key, value in fields.items():
        if isinstance(value, str) and value.strip() == "":
            fields[key] = None

    text_fields = ["invoice_number", "date", "vendor_name"]
    missing_keywords = [
        "not provided", "not specified", "not available",
        "not mentioned", "unspecified", "n/a", "none", "null"
    ]

    for key in text_fields:
        value = fields.get(key)
        if isinstance(value, str):
            if any(kw in value.lower().strip() for kw in missing_keywords):
                fields[key] = None

    missing = [k for k, v in fields.items() if v is None]
    result["missing_fields"] = missing

    total = len(required_fields)
    filled = total - len(missing)
    result["confidence"] = round(filled / total, 2) if total else 0.0

    result.setdefault("document_type", "invoice")

    return result
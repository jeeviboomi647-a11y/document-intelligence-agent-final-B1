PROMPT_TEMPLATE = """
Extract invoice_number, date, vendor_name, total_amount.

Return JSON only.

Text:
{raw_text}
"""
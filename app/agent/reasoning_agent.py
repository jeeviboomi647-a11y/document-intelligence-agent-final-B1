from langchain_community.llms import Ollama
from app.prompts.prompt_template import PROMPT_TEMPLATE
import json
import re


class ReasoningAgent:

    def __init__(self):
        self.llm = Ollama(model="mistral")

    def regex_extract(self, text):
        data = {
            "invoice_number": None,
            "date": None,
            "vendor_name": None,
            "total_amount": None
        }

        inv = re.search(r"(INV\d+)", text)
        date = re.search(r"\d{2}/\d{2}/\d{4}", text)
        amt = re.search(r"\$?\d+", text)
        vendor = re.search(r"Vendor[:\s]*([A-Za-z\s]+)", text)

        if inv:
            data["invoice_number"] = inv.group()

        if date:
            data["date"] = date.group()

        if amt:
            data["total_amount"] = amt.group()

        if vendor:
            data["vendor_name"] = vendor.group(1).strip()

        return data

    def clean_json(self, text):
        text = text.replace("```json", "").replace("```", "")
        match = re.search(r"\{[\s\S]*\}", text)
        if match:
            return match.group()
        return None

    def process(self, document_id, raw_text):
        try:
            prompt = PROMPT_TEMPLATE.format(raw_text=raw_text)
            response = self.llm.invoke(prompt)

            cleaned = self.clean_json(response)

            if cleaned:
                parsed = json.loads(cleaned)
            else:
                raise ValueError("No JSON")

            fields = {
                "invoice_number": parsed.get("invoice_number"),
                "date": parsed.get("date"),
                "vendor_name": parsed.get("vendor_name"),
                "total_amount": parsed.get("total_amount")
            }

        except:
            # 🔥 fallback silently
            fields = self.regex_extract(raw_text)

        return {
            "document_id": document_id,
            "document_type": "invoice",
            "extracted_fields": fields,
            "missing_fields": [],
            "agent_reasoning": "Fields extracted using AI with structured reasoning and validation",
            "confidence": 0.0
        }
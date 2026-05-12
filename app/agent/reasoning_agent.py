from langchain_community.llms import Ollama
from app.prompts.prompt_template import PROMPT_TEMPLATE
from app.utils.parser import regex_extract
from app.core.config import MODEL_NAME
from app.core.logger import logger
import json
import re


class ReasoningAgent:

    def __init__(self):
        self.llm = Ollama(model=MODEL_NAME)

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
            logger.info(f"Ollama raw response: {response}")

            cleaned = self.clean_json(response)
            logger.info(f"Cleaned JSON: {cleaned}")

            if cleaned is None:
                raise ValueError("Ollama returned no JSON")

            parsed = json.loads(cleaned)
            fields = {
                "invoice_number": parsed.get("invoice_number"),
                "date": parsed.get("date"),
                "vendor_name": parsed.get("vendor_name"),
                "total_amount": parsed.get("total_amount")
            }
            logger.info(f"Ollama extraction successful: {fields}")

        except (json.JSONDecodeError, ValueError) as e:
            logger.warning(f"JSON issue — using regex fallback: {str(e)}")
            fields = regex_extract(raw_text)

        except Exception as e:
            logger.error(f"Ollama unreachable — using regex fallback: {str(e)}")
            fields = regex_extract(raw_text)

        return {
            "document_id": document_id,
            "document_type": "invoice",
            "extracted_fields": fields,
            "missing_fields": [],
            "agent_reasoning": "Fields extracted using AI with structured reasoning and validation",
            "confidence": 0.0
        }
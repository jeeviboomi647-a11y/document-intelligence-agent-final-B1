import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def llm_extract(text: str):
    try:
        prompt = f"""
        Extract the following fields from the text and return ONLY JSON:
        - invoice_number
        - date
        - total_amount
        - vendor_name

        Text:
        {text}

        Output format:
        {{
            "invoice_number": "",
            "date": "",
            "total_amount": "",
            "vendor_name": ""
        }}
        """

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        output_text = result.get("response", "")

        # Convert string → JSON
        extracted_data = json.loads(output_text)

        return {
            "extracted_fields": extracted_data
        }

    except Exception as e:
        print("LLM extraction error:", str(e))
        return None
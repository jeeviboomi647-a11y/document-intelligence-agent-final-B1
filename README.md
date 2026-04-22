

# Document Intelligence Agent

An AI-powered invoice extraction system built with FastAPI and a locally hosted Mistral LLM via Ollama. The system parses unstructured invoice text and returns validated, structured JSON.

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.10 |
| API Framework | FastAPI |
| ASGI Server | Uvicorn |
| LLM Runtime | Ollama (Mistral) |
| LLM Integration | LangChain, langchain-community |
| Validation | Pydantic v1 |
| Testing | Pytest, FastAPI TestClient |
| Config | python-dotenv |
| Logging | Python logging module |

---

## Project Structure

```
document-intelligence-agent/
├── app/
│   ├── main.py                    # Application entry point
│   ├── api/
│   │   └── routes.py              # POST /extract endpoint
│   ├── agent/
│   │   ├── reasoning_agent.py     # LLM call + regex fallback
│   │   └── extractor.py           # Alternate Ollama HTTP extractor (not connected to pipeline)
│   ├── services/
│   │   └── extraction_service.py  # Orchestrates agent and validator
│   ├── utils/
│   │   ├── validator.py           # Normalization, missing field detection, confidence score
│   │   ├── parser.py              # Advanced regex patterns (defined, not yet wired in)
│   │   ├── text_to_number.py      # Word-to-number conversion (defined, not yet wired in)
│   │   └── exceptions.py          # Custom exceptions
│   ├── prompts/
│   │   └── prompt_template.py     # LLM prompt
│   ├── models/
│   │   └── schema.py              # Pydantic request/response models
│   └── core/
│       ├── config.py              # Environment config
│       └── logger.py              # Logger setup
├── tests/
│   └── test_api.py                # 10 Pytest integration tests
├── data/
│   ├── input/sample_input.json
│   └── output/sample_output.json
├── logs/
│   └── app.log
├── screenshots/
├── requirements.txt
└── run.sh

```

---

## How It Works

1. Client sends a `POST /extract` request with raw invoice text
2. `ReasoningAgent` sends the text to Mistral via Ollama using a structured prompt
3. LLM response is parsed for a JSON object
4. If the LLM fails, a regex-based extractor runs as fallback
5. `validator.py` normalizes the output and calculates a confidence score
6. Final structured response is returned

### Fallback Mechanism

The system uses a **regex-based fallback** inside `reasoning_agent.py`. If the LLM returns invalid JSON or fails for any reason, the agent silently switches to regex extraction to ensure the API always returns a usable response.

> Note: `app/utils/parser.py` and `app/utils/text_to_number.py` contain more advanced regex and word-to-number logic but are **not currently connected** to the active pipeline. They are available for future integration.

---

## Validation

Applied to every response by `app/utils/validator.py`:

- Date normalization — supports `DD/MM/YYYY`, `DD-MM-YYYY`, `DD Month YYYY`, `YYYY-MM-DD`
- Amount normalization — strips currency symbols, converts to float
- Placeholder cleanup — converts LLM filler values (`"not provided"`, `"N/A"`, `"none"`) to `null`
- Missing field detection — lists any field where value is `null`
- Confidence score — `filled_fields / total_fields`, rounded to 2 decimal places

---

## API Reference

### POST /extract

**Request:**
```json
{
  "document_id": "DOC001",
  "raw_text": "Invoice No: INV123 Date: 12/02/2024 Total: $500 Vendor: ABC Pvt Ltd"
}
```

**Response:**
```json
{
  "status": "success",
  "code": 200,
  "message": "Extraction completed using AI",
  "data": {
    "document_id": "DOC001",
    "document_type": "invoice",
    "extracted_fields": {
      "invoice_number": "INV123",
      "date": "12/02/2024",
      "vendor_name": "ABC Pvt Ltd",
      "total_amount": 500.0
    },
    "missing_fields": [],
    "agent_reasoning": "Fields extracted using AI with structured reasoning and validation",
    "confidence": 1.0
  }
}
```

### GET /

Returns service status.

---

## Setup and Running

**Prerequisites:** Python 3.10+, Ollama installed

```bash
# 1. Clone the repository
git clone https://github.com/your-username/document-intelligence-agent.git
cd document-intelligence-agent

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Pull and start the Mistral model (keep running in a separate terminal)
ollama pull mistral
ollama run mistral

# 5. Start the server
bash run.sh
# or
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Swagger UI available at: `http://127.0.0.1:8000/docs`

---

## Running Tests

Ollama must be running before executing tests.

```bash
pytest tests/test_api.py -v
```

| # | Test | Description |
|---|---|---|
| 1 | test_valid_invoice | All fields present, confidence >= 0.5 |
| 2 | test_missing_vendor | Invoice without vendor name |
| 3 | test_empty_input | Empty raw_text, expects graceful response |
| 4 | test_partial_data | Only invoice number and amount |
| 5 | test_different_format | Alternate label styles (Bill No, amount) |
| 6 | test_wrong_date_format | Invalid date — system should not crash |
| 7 | test_only_amount | Only total amount in text |
| 8 | test_no_invoice_number | Date, vendor, and amount only |
| 9 | test_random_text | Irrelevant text, low confidence expected |
| 10 | test_large_amount | Large monetary value ($100,000) |

---

## Requirements

```
fastapi>=0.100.0,<1.0.0
uvicorn>=0.23.0,<1.0.0
langchain>=0.1.0,<0.2.0
langchain-community>=0.0.30,<0.1.0
pydantic>=1.10.0,<2.0.0
ollama>=0.1.7,<0.2.0
python-dotenv>=1.0.0,<2.0.0
```

> This project uses Pydantic v1. If Pydantic v2 is installed, downgrade with `pip install "pydantic>=1.10.0,<2.0.0"`.

---

## Logging

All pipeline activity is written to `logs/app.log`.

Logged events: API calls, document processing start/end, raw LLM output, validated results, errors, and fallback triggers.

---

## Conclusion

This project implements a complete document intelligence pipeline using a locally hosted LLM. It combines AI-based reasoning with rule-based validation to extract structured data from unstructured invoice text reliably.

The system is designed to handle real-world input variations — missing fields, inconsistent date formats, ambiguous amounts, and LLM failures — without breaking. The regex fallback ensures the API always returns a usable response, and the validation layer enforces consistent output regardless of how the data was extracted.

The test suite covers 10 scenarios including valid, partial, edge case, and error inputs, confirming the pipeline behaves correctly across different conditions.





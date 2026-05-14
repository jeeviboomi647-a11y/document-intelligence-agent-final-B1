# Document Intelligence Agent 🧠

> An AI-powered REST API that converts raw, unstructured invoice text into clean, validated JSON — using a locally hosted Mistral LLM with an intelligent regex fallback.

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Mistral-black?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v1-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/1.10/)
[![Pytest](https://img.shields.io/badge/Tests-10%20Passed-22C55E?style=for-the-badge&logo=pytest&logoColor=white)](./tests/test_api.py)

**Author:** G. Boomika

---

## Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage Examples](#usage-examples)
- [API Reference](#api-reference)
- [Sample Input & Output](#sample-input--output)
- [Validation Pipeline](#validation-pipeline)
- [Fallback Mechanism](#fallback-mechanism)
- [Configuration](#configuration)
- [Test Suite](#test-suite)
- [Logging](#logging)
- [Known Limitations](#known-limitations)
- [Roadmap](#roadmap)
- [Acknowledgements](#acknowledgements)

---

## About the Project

**Document Intelligence Agent** is a REST API that takes raw, unstructured invoice text and returns structured, validated JSON — powered by **Mistral LLM running locally via Ollama**. No cloud. No API key. Runs fully on your machine.

### Why this project?

Manual invoice data entry is slow and error-prone. This project automates that using AI — the LLM understands context, extracts the right fields, and if it ever fails, a regex fallback takes over silently so the API always returns something useful.

---

## Features

- **AI-Powered Extraction** — Mistral LLM extracts invoice fields with context-aware reasoning
- **Regex Fallback** — Auto-switches to pattern matching if LLM fails or times out
- **Output Validation** — Normalizes dates, strips currency symbols, clears junk values (`N/A`, `none`, etc.)
- **Confidence Scoring** — Returns a `0.0 – 1.0` score based on how many fields were found
- **Missing Field Detection** — Reports every field that couldn't be extracted
- **Structured Logging** — Full pipeline activity saved to `logs/app.log`
- **Auto Swagger UI** — Interactive API docs at `/docs`, zero setup needed
- **10-Case Test Suite** — Covers valid, partial, edge-case, and error inputs

---

## System Architecture

![System Architecture](architecture.png)

```
┌─────────────────────────────────────────────┐
│              CLIENT REQUEST                 │
│     POST /extract → { raw invoice text }    │
└───────────────────┬─────────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │  FastAPI (routes.py)  │
        │  Validate → Route     │
        └───────────┬───────────┘
                    │
                    ▼
        ┌────────────────────────────────┐
        │  Extraction Service            │
        │  (extraction_service.py)       │
        └───────────┬────────────────────┘
                    │
                    ▼
        ┌────────────────────────────────────────┐
        │  ReasoningAgent (reasoning_agent.py)   │
        │                                        │
        │  • Formats prompt                      │
        │  • Calls Mistral via Ollama ───────────┼──► Local LLM
        │  • Parses JSON response                │
        │                                        │
        │  If LLM fails:                         │
        │  • regex_extract() ────────────────────┼──► parser.py
        └───────────┬────────────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │  Validator            │
        │  (validator.py)       │
        │  • Normalize date     │
        │  • Normalize amount   │
        │  • Clean placeholders │
        │  • Missing fields     │
        │  • Confidence score   │
        └───────────┬───────────┘
                    │
                    ▼
          ✅ Structured JSON Response
```

---

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Language | Python 3.10 | Core runtime |
| API Framework | FastAPI | REST API + auto Swagger docs |
| ASGI Server | Uvicorn | Async server |
| LLM Runtime | Ollama | Runs Mistral locally |
| LLM Integration | LangChain + langchain-community | LLM invocation |
| Data Validation | Pydantic v1 | Request / response schema |
| Testing | Pytest + FastAPI TestClient | Integration tests |
| Configuration | python-dotenv | `.env` config |
| Logging | Python `logging` | Pipeline logging |

---

## Project Structure

```
document-intelligence-agent/
│
├── app/
│   ├── main.py                        # FastAPI app init
│   ├── api/
│   │   └── routes.py                  # POST /extract · GET /
│   ├── agent/
│   │   ├── reasoning_agent.py         # LLM call · JSON parse · regex fallback
│   │   └── extractor.py               # Alternate extractor (reference only)
│   ├── services/
│   │   └── extraction_service.py      # Orchestrates agent + validator
│   ├── models/
│   │   └── schema.py                  # Pydantic request/response models
│   ├── prompts/
│   │   └── prompt_template.py         # LLM prompt template
│   ├── utils/
│   │   ├── validator.py               # Normalization · confidence · missing fields
│   │   ├── parser.py                  # Regex fallback engine
│   │   ├── text_to_number.py          # Word-to-number converter
│   │   ├── ocr.py                     # OCR utility (scaffolded)
│   │   └── exceptions.py              # Custom BusinessException
│   └── core/
│       ├── config.py                  # Loads MODEL_NAME from .env
│       └── logger.py                  # Logger setup
│
├── tests/
│   └── test_api.py                    # 10 Pytest integration tests
├── data/
│   ├── input/sample_input.json        # Example request
│   └── output/sample_output.json      # Example response
├── logs/
│   └── app.log                        # Auto-generated at runtime
├── screenshots/
│   ├── pytest_10_passed.png
│   ├── test_full_success_output.png
│   ├── test2_missing.png
│   └── test_date_normalization.png
├── architecture.png
├── requirements.txt
├── run.sh
└── README.md
```

---

## Getting Started

### Prerequisites

| Tool | Version | Link |
|---|---|---|
| Python | 3.10+ | [python.org](https://www.python.org/downloads/) |
| Ollama | Latest | [ollama.com](https://ollama.com/download) |
| Git | Any | [git-scm.com](https://git-scm.com/) |

### Installation

```bash
# Clone the repository
git clone https://github.com/jeeviboomi647-a11y/document-intelligence-agent.git
cd document-intelligence-agent

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

> ⚠️ This project uses **Pydantic v1**. If you have v2 installed:
> ```bash
> pip install "pydantic>=1.10.0,<2.0.0"
> ```

### Running the Server

```bash
# Pull Mistral model — one-time download (~4 GB)
ollama pull mistral

# Terminal 1 — keep this open
ollama run mistral

# Terminal 2 — start the server
bash run.sh
# or
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

| Interface | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Health Check | http://127.0.0.1:8000/ |

---

## Usage Examples

**Using curl:**

```bash
curl -X POST http://127.0.0.1:8000/extract \
  -H "Content-Type: application/json" \
  -d '{
    "document_id": "DOC001",
    "raw_text": "Invoice No: INV123 Date: 12/02/2024 Total: $500 Vendor: ABC Pvt Ltd"
  }'
```

**Using Python:**

```python
import requests

response = requests.post("http://127.0.0.1:8000/extract", json={
    "document_id": "DOC001",
    "raw_text": "Invoice No: INV123 Date: 12/02/2024 Total: $500 Vendor: ABC Pvt Ltd"
})

print(response.json())
```

**Using Swagger UI:**

Open `http://127.0.0.1:8000/docs` → click **POST /extract** → **Try it out** → paste invoice text → **Execute**.

---

## API Reference

### `POST /extract`

| Field | Type | Required | Description |
|---|---|---|---|
| `document_id` | `string` | ✅ | Unique identifier for the document |
| `raw_text` | `string` | ✅ | Raw invoice text to process |

**Success — `200`**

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

**Validation Error — `400`**

```json
{
  "status": "fail",
  "code": 400,
  "message": "document_id and raw_text are required",
  "data": null
}
```

**Server Error — `500`**

```json
{
  "status": "error",
  "code": 500,
  "message": "Internal Server Error",
  "data": null
}
```

### `GET /`

```json
{ "message": "Document Intelligence Agent is running" }
```

---

## Sample Input & Output

**Input** — `data/input/sample_input.json`

```json
{
  "document_id": "DOC001",
  "raw_text": "Invoice No: INV-2024-101 Date: 15-08-2024 Vendor Name: Sri Lakshmi Traders Total Amount: 12500"
}
```

**Output** — `data/output/sample_output.json`

```json
{
  "status": "success",
  "code": 200,
  "message": "Extraction completed using AI",
  "data": {
    "document_id": "DOC001",
    "document_type": "invoice",
    "extracted_fields": {
      "invoice_number": "INV-2024-101",
      "date": "15/08/2024",
      "vendor_name": "Sri Lakshmi Traders",
      "total_amount": 12500.0
    },
    "missing_fields": [],
    "agent_reasoning": "Fields extracted using AI with structured reasoning and validation",
    "confidence": 1.0
  }
}
```

---

## Validation Pipeline

Every result — AI or regex — passes through `app/utils/validator.py` before returning:

```
Raw Output
    ├── Normalize Date         DD-MM-YYYY / DD Month YYYY / YYYY-MM-DD  →  DD/MM/YYYY
    ├── Normalize Amount       Strip $, ₹, commas  →  float
    ├── Clean Placeholders     "N/A", "none", "null"  →  null
    ├── Clean Empty Strings    ""  →  null
    ├── Detect Missing Fields  invoice_number · date · vendor_name · total_amount
    └── Confidence Score       filled ÷ total  →  0.00 – 1.00
    ▼
  ✅ Validated Response
```

**Supported Date Formats:**

| Input | Example | Output |
|---|---|---|
| `DD/MM/YYYY` | `12/02/2024` | `12/02/2024` |
| `DD-MM-YYYY` | `15-08-2024` | `15/08/2024` |
| `DD Month YYYY` | `10 March 2024` | `10/03/2024` |
| `YYYY-MM-DD` | `2024-08-15` | `15/08/2024` |

---

## Fallback Mechanism

```
TIER 1 — AI Extraction (Primary)
  • Mistral LLM via Ollama
  • Context-aware invoice parsing
  • Returns structured JSON

  ↓ If LLM unavailable / bad JSON / timeout ↓

TIER 2 — Regex Fallback (Backup)
  • Pattern matching via parser.py
  • Extracts all 4 invoice fields
  • Always returns a response (null for missing fields)
```

The fallback is **completely transparent** — response structure is identical regardless of which tier ran.

---

## Configuration

Create a `.env` file in the project root:

```env
MODEL_NAME=mistral
```

| Variable | Default | Description |
|---|---|---|
| `MODEL_NAME` | `mistral` | Ollama model used for extraction |

To switch to another Ollama model:

```env
MODEL_NAME=llama3
```

If no `.env` is present, defaults to `mistral` automatically.

---

## Test Suite

```bash
# Ollama must be running before executing tests
pytest tests/test_api.py -v
```

![Pytest 10 Passed](screenshots/pytest_10_passed.png)

| Test | Scenario | Assertion |
|---|---|---|
| `test_valid_invoice` | All fields present | `confidence >= 0.5` |
| `test_missing_vendor` | No vendor name | `status == "success"` |
| `test_empty_input` | Empty `raw_text` | Returns `fail` or `error` |
| `test_partial_data` | Invoice number + amount only | Valid response |
| `test_different_format` | Labels: `Bill No`, `amount` | `status == "success"` |
| `test_wrong_date_format` | Invalid date `2024-99-99` | No crash |
| `test_only_amount` | Only `Total: $250` | Valid JSON response |
| `test_no_invoice_number` | Date + vendor + amount only | `status == 200` |
| `test_random_text` | Unrelated text | Low / zero confidence |
| `test_large_amount` | `$100,000` | `total_amount` in response |

**Live Swagger UI — Request:**

![Full Success Output](screenshots/test_full_success_output.png)

**Live Swagger UI — Response:**

![Full Success Output 1](screenshots/test_full_success_output_1.png)

---

## Logging

All pipeline activity is written to `logs/app.log`.

```log
INFO   Application started successfully
INFO   API /extract called
INFO   Started processing document: DOC001
INFO   Ollama raw response received
INFO   Cleaned JSON parsed successfully
INFO   Validated result: confidence 1.0
```

---

## Known Limitations

| Area | Detail |
|---|---|
| Date Ambiguity | `01/02/2024` assumed Day-first — month-first invoices may misparse |
| Single Document Type | `document_type` hardcoded as `"invoice"` — other types not supported yet |
| `extractor.py` | Reference only — not connected to the active pipeline |
| `text_to_number.py` | Implemented but only partially wired into the validator |
| `ocr.py` | Scaffolded but not connected to any endpoint yet |

---

## Roadmap

- [ ] Support additional document types — Purchase Orders, Receipts, Delivery Notes
- [ ] PDF and image input with OCR (`ocr.py` already scaffolded)
- [ ] Full `text_to_number.py` integration for word-based amounts
- [ ] Docker containerization
- [ ] Database integration to persist extraction history
- [ ] Web dashboard for document submission and review

---

## Author

**G. Boomika**

GitHub: [@heyboomi]( https://github.com/heyboomidocument-intelligence-agent-final-B1)

---

## Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/) — clean and fast API framework
- [Ollama](https://ollama.com/) — for simple local LLM inference
- [LangChain](https://www.langchain.com/) — for LLM integration and chaining
- [Mistral AI](https://mistral.ai/) — open-source Mistral model
- [Pydantic](https://docs.pydantic.dev/) — data validation
- [Shields.io](https://shields.io/) — README badges


AI-based document reasoning and extraction agent
# Document Intelligence Agent

## Project Overview
This project is an AI-powered Document Intelligence Agent developed using FastAPI and a local Large Language Model (LLM) through Ollama. The system is designed to extract structured information from unstructured invoice text by combining AI-based reasoning, validation logic, and fallback mechanisms.

The agent processes raw document text and converts it into a structured JSON format suitable for downstream processing or integration.

## Objective
The main objective of this project is to:
- Extract multiple fields from unstructured invoice text
- Apply reasoning using an AI model
- Handle incomplete or ambiguous inputs
- Normalize extracted data into standard formats
- Identify missing fields
- Generate a confidence score for extraction accuracy

## Tech Stack
- Python 3.10
- FastAPI (API framework)
- Uvicorn (ASGI server)
- Ollama (local LLM runtime)
- Mistral Model (AI reasoning)
- Regex (fallback extraction)
- Logging module (tracking execution)

## AI Model Details
The system uses the Mistral model via Ollama as a local Large Language Model.

Model Characteristics:
- Runs locally without external API dependency
- Processes unstructured text inputs
- Performs contextual understanding and field extraction
- Outputs structured JSON format

Model Role in Project:
- Identifies invoice-related fields such as:
  - Invoice Number
  - Date
  - Vendor Name
  - Total Amount
- Handles different text patterns using reasoning capability

Fallback Mechanism:
If the AI model fails to produce valid or complete output, a regex-based extraction method is used to ensure that the system still returns usable results.

## Processing Flow
1. User sends input through API
2. Raw text is passed to the AI model (Mistral via Ollama)
3. Model generates structured output
4. Validation layer processes output:
   - Converts total amount to float
   - Detects missing fields
   - Standardizes values
5. Confidence score is calculated based on extracted fields
6. Final structured response is returned

## Input Format
The API accepts input in the following format:
{
  "document_id": "DOC001",
  "raw_text": "Invoice No: INV123 Date: 12/02/2024 Total: $500 Vendor: ABC Pvt Ltd"
}

## Output Format
The API returns structured output in the following format:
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
    "agent_reasoning": "Fields extracted using AI with intelligent fallback handling",
    "confidence": 1.0
  }
}

## Validation Logic
- Checks for missing or null fields
- Converts monetary values into float format
- Ensures consistent output structure
- Calculates confidence score using:
  confidence = (number of filled fields / total fields)

## Logging System
The application includes a logging mechanism that records:
- API calls
- Processing steps
- Raw model output
- Validated output
- Final response status

Logs are stored in:
logs/app.log

## How to Run the Project

Step 1: Install dependencies
pip install -r requirements.txt

Step 2: Run the AI model
ollama run mistral

Step 3: Start the API server
uvicorn app.main:app --reload

Step 4: Test the API
Open the following URL in a browser:
http://127.0.0.1:8000/docs

## Features
- AI-based multi-field extraction
- Local LLM integration (Mistral via Ollama)
- Regex fallback mechanism
- Data validation and normalization
- Confidence score generation
- Structured API response
- Logging for full pipeline tracking

## Project Structure
- app/ : Core application logic
- api/ : API routes
- agent/ : AI reasoning logic
- services/ : Processing layer
- utils/ : Validation and helper functions
- logs/ : Log files
- data/ : Sample input and output
- screenshots/ : Execution proof

## Conclusion
This project successfully implements a complete document intelligence pipeline using a local AI model. It combines LLM-based reasoning with rule-based validation to ensure accurate and reliable data extraction. The system handles real-world input variations, maintains structured output, and is fully functional and ready for submission.

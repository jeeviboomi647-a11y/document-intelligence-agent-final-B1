import requests

url = "http://127.0.0.1:8000/extract"

data = {
    "document_id": "DOC001",
    "raw_text": "Invoice No: INV-001 Date: 10-04-2026 Total Amount: $500 Vendor: ABC Pvt Ltd"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())
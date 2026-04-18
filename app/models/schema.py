from pydantic import BaseModel
from typing import Dict, List, Optional

class DocumentRequest(BaseModel):
    document_id: str
    raw_text: str

class BaseResponse(BaseModel):
    status: str
    code: int
    message: str

class SuccessResponse(BaseResponse):
    data: Dict

class FailureResponse(BaseResponse):
    missing_fields: List[str]

class ErrorResponse(BaseResponse):
    error_details: Optional[str]
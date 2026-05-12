from fastapi import APIRouter
from app.services.extraction_service import process_document
from app.models.schema import DocumentRequest
from app.core.logger import logger

router = APIRouter()


@router.post("/extract")
def extract(data: DocumentRequest):
    try:
        logger.info("API /extract called")

        if not data.document_id or not data.raw_text:
            return {
                "status": "fail",
                "code": 400,
                "message": "document_id and raw_text are required",
                "data": None
            }

        return process_document(data.document_id, data.raw_text)

    except Exception as e:
        logger.error(f"API error: {str(e)}")
        return {
            "status": "error",
            "code": 500,
            "message": "Internal Server Error",
            "data": None
        }
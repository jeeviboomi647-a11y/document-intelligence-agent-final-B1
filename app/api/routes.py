from fastapi import APIRouter
from app.services.extraction_service import process_document
from app.core.logger import logger

router = APIRouter()

@router.post("/extract")
def extract(data: dict):
    try:
        logger.info("API /extract called")

        document_id = data.get("document_id")
        raw_text = data.get("raw_text")

        if not document_id or not raw_text:
            logger.warning("Missing document_id or raw_text")

            return {
                "status": "fail",
                "code": 400,
                "message": "document_id and raw_text are required",
                "data": None
            }

        result = process_document(document_id, raw_text)

        logger.info("API response sent successfully")

        return result

    except Exception as e:
        logger.error(f"API error: {str(e)}")

        return {
            "status": "error",
            "code": 500,
            "message": "Internal Server Error",
            "data": None
        }
from app.agent.reasoning_agent import ReasoningAgent
from app.utils.validator import validate_output
from app.utils.exceptions import BusinessException
from app.core.logger import logger

agent = ReasoningAgent()


def process_document(document_id: str, raw_text: str):
    try:
        if not document_id or not raw_text:
            raise BusinessException("document_id and raw_text cannot be empty")

        logger.info(f"Started processing document: {document_id}")

        result = agent.process(document_id, raw_text)

        logger.info(f"Raw extraction result: {result}")

        validated_result = validate_output(result)

        logger.info(f"Validated result: {validated_result}")

        return {
            "status": "success",
            "code": 200,
            "message": "Extraction completed using AI",
            "data": validated_result
        }

    except BusinessException as be:
        logger.warning(f"Business error: {be.message}")
        return {
            "status": "fail",
            "code": 400,
            "message": be.message,
            "data": None
        }

    except Exception as e:
        logger.error(f"Error processing document: {str(e)}")
        return {
            "status": "error",
            "code": 500,
            "message": "Internal Server Error",
            "data": None
        }
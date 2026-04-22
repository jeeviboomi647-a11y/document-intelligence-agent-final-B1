from fastapi import FastAPI
from app.api.routes import router
from app.core.logger import logger

app = FastAPI(title="Document Intelligence Agent")

app.include_router(router)

@app.on_event("startup")
def startup_event():
    logger.info("Application started successfully")

@app.get("/")
def home():
    return {"message": "Document Intelligence Agent is running"} 
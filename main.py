from fastapi import FastAPI
from dotenv import load_dotenv
from api.routers import router
from log_config import setup_logging
import logging
import uvicorn

load_dotenv()
setup_logging()

logger = logging.getLogger("APP")
logger.info("RAG API started")

app = FastAPI(title="RAG API")
app.include_router(router)


if __name__ == "__main__":
            uvicorn.run("main:app", 
            host="127.0.0.1", 
            port=8000,
            log_level="info",
            access_log=True,
            reload=True
            )

import logging

from fastapi import FastAPI

from config import settings
from routers import router


# Logging
def setup_logging():
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=getattr(logging, settings.LOG_LEVEL.upper()),
    )
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.error").setLevel(logging.INFO)

def create_app() -> FastAPI:
    setup_logging()
    logger = logging.getLogger("main")
    logger.info("🚀 Starting Telegram Vacancy Scraper API...")

    # Creating a FastAPI application
    app = FastAPI(
        title=settings.NAME,
        version=settings.VERSION,
        root_path=settings.ROOT_PATH,
    )

    # Adding routers
    app.include_router(router)

    return app

app = create_app()

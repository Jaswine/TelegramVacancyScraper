
import logging
from pydoc import pager

from fastapi import APIRouter, HTTPException, status
from datetime import datetime, timedelta, timezone
from telethon.sync import TelegramClient

from schemas import VacancyParseRequest, VacancyParsePaginationSchema
from config import BaseSettings
from src.config import settings

router = APIRouter(prefix="", tags=["Main"])

logger = logging.getLogger(__name__)

# -------------------------
# Get Vacancies
# -------------------------
@router.get("/parse",
            response_model=VacancyParseRequest,
            status_code=status.HTTP_200_OK)
async def get_vacancies(
        request_data: VacancyParseRequest
):
    try:
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=request_data.period)

        if not request_data.channels:
            raise HTTPException(
                status_code=400,
                detail="Укажите хотя бы одно ключевое слово и хотя бы один канал",
            )

        async with TelegramClient('job_parser_session',
                            settings.API_ID.get_secret_value(),
                            settings.API_HASH.get_secret_value()) as client:
            print("TELEGRAM CLIENT CONNECTED")

            for channel in request_data.channels:
                print(f"CHANNELS: [{channel}]...")

                async for message in client.iter_messages(channel):
                    print(f"MESSAGES: [{message}] ...")

                    if message.date < cutoff_date:
                        break

                    if message.text:
                        text_lower = message.text.lower()
                        if any(kw in text_lower for kw in request_data.keywords):
                            print(f"[{channel}] {message.date}: {message.text[:100]}...")


        return VacancyParsePaginationSchema(page = 1,
                                            page_size=1,
                                            total=0,
                                            items=[])
    except Exception:
        logger.exception(
            "Unexpected error during registration",
        )
        raise
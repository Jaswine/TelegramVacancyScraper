import logging

from fastapi import APIRouter, HTTPException, status
from datetime import datetime, timedelta, timezone
from telethon.sync import TelegramClient

from schemas import VacancyParseRequest, VacancyParsePaginationSchema, VacancyParseSchema
from src.config import settings
from src.utils import matches_keywords, extract_peer_id, looks_like_vacancy, matches_negative_keywords, \
    extract_apply_url, build_post_url

router = APIRouter(prefix="", tags=["Main"])

logger = logging.getLogger(__name__)

# -------------------------
# Get Vacancies
# -------------------------
@router.post("/parse",
            response_model=VacancyParsePaginationSchema,
            status_code=status.HTTP_200_OK)
async def get_vacancies(
        request_data: VacancyParseRequest
):
    try:
        # Вычисляем дату
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=request_data.period)

        # Проверка на наличие каналов для прокрутки
        if not request_data.channels:
            raise HTTPException(
                status_code=400,
                detail="Укажите хотя бы один канал",
            )

        vacancies = []

        # Запуск Телеграм клиента и подключение к нему,
        #   сессия что войдет в ваш аккаунт и возьмет из нужного канала нужные вакансии
        async with TelegramClient('job_parser_session',
                            settings.API_ID.get_secret_value(),
                            settings.API_HASH.get_secret_value()) as client:
            logger.info(
                "Connected to Telegram client; channels_count=%d, cutoff_date=%s",
                len(request_data.channels),
                cutoff_date.isoformat(),
            )

            # Прокручиваем список канала, вытаскивая по одному и делая запрос
            for channel in request_data.channels:
                # Показатели отсканированных аккаунтов и обработанных успешно
                scanned_count, matched_count = 0, 0
                logger.info("Scanning channel=%s until %s", channel, cutoff_date.isoformat())

                try:
                    # Берем сообщение и прокручиваем
                    async for message in client.iter_messages(channel):
                        scanned_count += 1

                        # Проверяем совпадение дат
                        if message.date < cutoff_date:
                            logger.debug(
                                "Reached cutoff date on channel=%s at message_id=%s (date=%s)",
                                channel,
                                message.id,
                                message.date.isoformat(),
                            )
                            break

                        # Проверяем наличие текста
                        if not message.message:
                            logger.debug(
                                "Skipped empty message_id=%s on channel=%s",
                                message.id,
                                channel,
                            )
                            continue

                        # Фильтруем
                        keywords = [kw.lower() for kw in (request_data.keywords or []) if kw.strip()]
                        negative_keywords = [kw.lower() for kw in (request_data.negative_keywords or []) if kw.strip()]

                        if not matches_keywords(message.message, keywords):
                            continue

                        if not matches_negative_keywords(message.message, negative_keywords):
                            continue

                        # Удаляем всякие новости
                        if not looks_like_vacancy(message.message):
                            continue

                        peer_id = extract_peer_id(message)

                        reply_button_url = extract_apply_url(message.reply_markup)
                        post_url = build_post_url(channel, message.id, peer_id)

                        # Добавляем в список вакансий
                        vacancies.append(
                            VacancyParseSchema(
                                id=message.id,
                                peer_id=peer_id,
                                date=message.date,
                                message=message.message,
                                views=message.views or 0,
                                reply_button_url=reply_button_url,
                                post_url=post_url
                            )
                        )

                        # Ставим отметочку что еще один пост был обработан
                        matched_count += 1

                        logger.debug(
                            "Matched vacancy: channel=%s msg_id=%s peer_id=%s views=%s preview=%r",
                            channel,
                            message.id,
                            peer_id,
                            message.views or 0,
                            message.message.replace("\n", " ")[:50],
                        )

                except Exception as e:
                    logger.exception("Failed while scanning channel=%s, error: %d", channel, e)
                    raise

            logger.info(
                "Finished channel=%s: scanned=%d, matched=%d",
                channel,
                scanned_count,
                matched_count,
            )

        # Добавить кеширование в редиссссс

        return VacancyParsePaginationSchema(
                page = 1,
                page_size=1,
                total=len(vacancies),
                items=vacancies
            )
    except Exception:
        logger.exception(
            "Unexpected error during registration",
        )
        raise
# Telegram Vacancy Scraper

__________________


## 🚀 Quick Start

### Local Development (Recommended)

> uvicorn main:app --reload

### Run migrations

#### 1. Prerequisites

- Python 3.11+

#### 2. Install Dependencies

```bash
# Install uv, create virtual environment, and setup pre-commit hooks
make setup

# Install project dependencies
make install
```

#### 3. Configure Environment Variables

Create `.env` file:

```bash
cp .env.example .env
```

Fill in the values:

```bash 
API_ID=12345423
API_HASH=12hafln...jnw29
```

How to get API_ID and API_HASH:

1. Open https://my.telegram.org and sign in with your phone number (the code will arrive in Telegram).
2. Go to the "API development tools" section.
3. If you haven't created an app yet, fill in App title and Short name (using Latin characters),
select a Platform, and click "Create application".
4. Copy the numeric "App api_id" into API_ID and the string "App api_hash" into API_HASH.


#### 5. Run API

**In first terminal (WhatsApp API):**
```bash
make run-api
```

#### 6. Test API

- **API:** Open http://0.0.0.0:8000/api/ to view API
- **API Endpoints: ** Open http://127.0.0.1:8100/docs to view API Endpoints



## 📨 Telegram Message Payload

### Пример входящего сообщения из Telegram (Telethon)

```javascript
Message(
    id=1933, 
    peer_id=PeerChannel(channel_id=2367224760), 
    date=datetime.datetime(2026, 12, 6, 11, 43, 55, tzinfo=datetime.timezone.utc), 
    message='Senior FullStack QA Engineer with Python (Programming language) в CoinsPaid: https://www.remocate.app/jobs/senior-fullstack-qa-engineer-with-python-programming-language-coinspaid\n\nМожно работать удалённо. Зарплата в валюте.\n\nПри отклике укажите, что нашли вакансию на Remocate.', 
    out=False, 
    mentioned=False, 
    media_unread=False, 
    silent=False, 
    post=True, 
    from_scheduled=False, 
    legacy=False, 
    edit_hide=False, 
    pinned=False, 
    noforwards=False, 
    invert_media=False, 
    offline=False, 
    video_processing_pending=False, 
    paid_suggested_post_stars=False, 
    paid_suggested_post_ton=False, 
    from_id=None, 
    from_boosts_applied=None, 
    from_rank=None, 
    saved_peer_id=None, 
    fwd_from=None, 
    via_bot_id=None, 
    via_business_bot_id=None, 
    guestchat_via_from=None, 
    reply_to=None, 
    media=None, 
    reply_markup=None, 
    entities=[MessageEntityBold(offset=66, length=9), 
    MessageEntityUrl(offset=77, length=101), 
    MessageEntityItalic(offset=225, length=52)], 
    views=183, 
    forwards=2, 
    replies=None, 
    edit_date=None, 
    post_author=None, 
    grouped_id=None, 
    reactions=None, 
    restriction_reason=[], 
    ttl_period=None, 
    quick_reply_shortcut_id=None, 
    effect=None, 
    factcheck=None, 
    report_delivery_until_date=None, 
    paid_message_stars=None, 
    suggested_post=None, 
    schedule_repeat_period=None, 
    summary_from_language=None, 
    rich_message=None
)
```

### Пример важных полей входящего сообщения из Telegram (Telethon)

```javascript
Message(
    id=1933, 
    peer_id=PeerChannel(channel_id=2367224760), 
    date=datetime.datetime(2026, 12, 6, 11, 43, 55, tzinfo=datetime.timezone.utc), 
    message='Senior FullStack QA Engineer with Python (Programming language) в CoinsPaid: https://www.remocate.app/jobs/senior-fullstack-qa-engineer-with-python-programming-language-coinspaid\n\nМожно работать удалённо. Зарплата в валюте.\n\nПри отклике укажите, что нашли вакансию на Remocate.', 
    views=183, 
)
```
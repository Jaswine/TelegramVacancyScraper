# Telegram Vacancy Scraper


## ✒️ Description

For automatic parsing vacancies from telegram accounts and filter them.

<img width="2560" height="1600" alt="front_1" src="https://github.com/user-attachments/assets/18d2b4d0-b927-4d91-93ac-ca7f7f33e216" />

# ✨ Futures

- [+] - Добавить возможность также ввести список слов исключений
- [+] - как-то отфильтровывать вакансии от новостей, рекламы и прочего мусора (по ключевым словам?!)
- [+] - возможность просто кинуть файл со списком всех полей и не париться или скачать текущий список настроенный чтобы потом кинуть
- [ ] добавить сортировку по просмотрам, датам, туды-сюды, вне зависимости от расположения канала в списке поля фильтра по каналам
- [ ] добавить кеширование вакансий в редис чтобы не при повторном запросе меньше 10 минут не трогать telegram
- [+] - выводить кнопочку "Откликнуться" если она есть там и нет телеграм ников
- [+] - добавить кнопку для быстрого перехода в канал, желательно к конкретному посту
- [ ] выводить название вакансии отдельно большими буквами, если оно есть
- [ ] выводить всякие медиа над постом
- [ ] сделать более современненький стильненький дизайн
- [ ] сделать более удобный ввод телефона, кода телеграм и других данных при создании сессии, возможно во фронте
- [ ] добавить возможность создавать разные фильтры со своим набором параметров (групп тг каналов и ключевых слов для поиска) (добавить простую SQlite бд?!)
- [ ] реализация фильтра - И / ИЛИ (или учитывать наличие всех ключевых слов или только одного)
- [ ] добавить возможность выбрать нужна ли просто фильтрация на наличие какого-то слова всех постов или именно поиск конкретных вакансий

## 🗃️ Architecture

**Tech Stack:**
- Python 3.11+
- Fast API
- React 


## 🚀 Quick Start

### Local Development (Recommended)

> uvicorn main:app --reload

### Run migrations

#### 1. Prerequisites

- Python 3.11+ 
- Node.js 20+ 
- Telegram API credentials (`API_ID` и `API_HASH`) with [my.telegram.org](https://my.telegram.org)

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

**In the terminal:**
```bash
make run-api
```

#### 6. Install Dependencies for WEB Version

**In the terminal:**
```bash
npm install
```

#### 7. Run WEB

**In the terminal:**
```bash
npm run dev
```

#### 8. Test API & WEB

- **API:** Open http://0.0.0.0:8000/api/ to view API
- **API Endpoints:** Open http://127.0.0.1:8100/docs to view API Endpoints
- **WEB:** Open http://localhost:5173/ to view WEB


## 🛠️ Available Commands

All commands are executed via `make`:

### Environment Management
- `make setup` — install uv, create virtual environment and activate pre-commit hooks
- `make install-back` — install backend dependencies from pyproject.toml
- `make install-front` — install frontend dependencies
- `make clean` — remove temporary files

### Local Run
- `make run-api` — run API
- `make run-front` — run Front
- `run-all` - run all


## 📂 Project Structure

```
vacancy-parser/ 
├── docs/                   # Docs 
├── src/
│   ├── config.py           # Settings 
│   ├── main.py           
│   ├── routers.py          # Routers
│   ├── schemas.py          # Schemas
│   └── utils.py            # Utils
├── tests/
│   └── main.py 
├── .env.example
├── .python-version
├── makefile
├── poetry.lock
├── pyproject.toml
├── README.md               # Documentation
├── test_filters.json       # Test json for web
└── uv.lock
```


## 📨 Telegram Message Payload

### Пример входящего сообщения из Telegram (Telethon)

```javascript
Message(
    id=1933, 
    peer_id=PeerChannel(channel_id=2367224760), 
    date=datetime.datetime(2026, 12, 6, 11, 43, 55, tzinfo=datetime.timezone.utc), 
    message='Senior FullStack QA Engineer with Python...', 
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
    message='Senior FullStack QA Engineer with Python...', 
    views=183, 
)
```


## 🔧 Configuration

### Environment Variables

#### Required Variables

| Variable        | Description       | Example (Local)   | Example (Prod)        |
|-----------------|-------------------|-------------------|-----------------------|
| `API_ID`        | Telegram app_id   | `123456543`       | `123456543`           |
| `API_HASH`      | Telegram api_hash | `12hafln...jnw29` | `12hafln...jnw29`     |

#### Optional Variables (with defaults)

| Variable          | Description             | Default Value |
|-------------------|-------------------------|---------------|
| `LOG_LEVEL`       | Logging level           | `INFO`        |


# Tests

```json
{
	"channels": ["remocatedevs", "devkz_jobs", "iGaming_work", "workingincrypto", "opento_dev", "cryptoheadhunter", "workitkz", "Remoteit", "JobOfferInside", "choicy_work", "web30job"],
	"keywords": ["support","поддержка"],
	"negative_keywords": [],
	"period": 10
}
```

```shell
curl --request GET \
  --url http://0.0.0.0:8100/api/parse \
  --header 'Content-Type: application/json' \
  --header 'User-Agent: insomnia/12.0.0' \
  --data '{
	"channels": ["remocatedevs", "devkz_jobs", "iGaming_work", "workingincrypto", "opento_dev", "cryptoheadhunter", "workitkz", "Remoteit", "JobOfferInside", "choicy_work", "web30job"],
	
	"keywords": ["support", "python", "java", "devops", "сис админ", "sys admin", "manager", "assistant", "ассистент", "поддержка", "javascript"],
	
	"negative_keywords": [],
	
	"period": 10
}'
```

[//]: # (## 📚 Documentation)

[//]: # (## 📊 Monitoring)


## 🐛 Issues and Support

If you encounter problems:
1. Check logs: open local terminal with logs
2. Check environment variables in `.env`
3. Create issue in GitHub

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

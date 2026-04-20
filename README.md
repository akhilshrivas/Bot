# FastAPI Groq + D-ID Avatar Service

This project exposes a `POST /chat` endpoint that:

1. Sends the user query to Groq using `llama3-8b-8192`
2. Uses the generated text to create a D-ID avatar video
3. Returns the text response together with the avatar video metadata

## Project structure

```text
app/
  api/
    routes/
    schemas/
  core/
  services/
  main.py
```

## Setup

1. Create and activate a virtual environment
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in your API keys

## Run

```bash
uvicorn app.main:app --reload
```

## Request example

```bash
curl -X POST http://127.0.0.1:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"query\":\"Give me a short welcome message for a product demo.\"}"
```

## Response shape

```json
{
  "query": "Give me a short welcome message for a product demo.",
  "text_response": "Welcome to our product demo...",
  "avatar": {
    "talk_id": "tlk_xxx",
    "status": "done",
    "video_url": "https://..."
  }
}
```

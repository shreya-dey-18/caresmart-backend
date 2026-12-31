# CareSmart AI Backend

FastAPI backend for CareSmart AI: an HSA/FSA pattern recognition, fraud detection, and WebAuthn security engine.

## Tech Stack
- Python & FastAPI
- Pydantic (schema validation)
- SQLAlchemy / SQLite (local development)
- Uvicorn

## API Routes
- `GET /` — Health check
- `/api/v1` — Receipts, authentication, and store endpoints (`auth.py`, `receipts.py`, `store.py`)
- Interactive docs available at `/docs`

## Run Locally
```bash
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

```
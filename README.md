# AI Business Assistant

An AI-powered customer enquiry assistant built using Python and FastAPI.

## Day 1 Progress

- Created FastAPI application.
- Implemented Home API.
- Implemented Health Check API.
- Created Customer Enquiry API.
- Used Pydantic for request validation.
- Tested APIs using Swagger UI.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Git and GitHub

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Home |
| GET | /health | Health check |
| POST | /ask | Customer enquiry |

## Run Locally

```bash
pip install "fastapi[standard]"
fastapi dev main.py
```

Open http://127.0.0.1:8000/docs to test the APIs.

## Future Improvements

- Integrate an LLM.
- Add institute knowledge base.
- Store customer enquiries.
- Build an admin dashboard.
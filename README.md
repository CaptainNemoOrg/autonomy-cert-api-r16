# Autonomous Certification API

A minimal FastAPI service for autonomous certification.

## Endpoints

- `GET /health` - Health check endpoint
- `POST /certifications` - Create a new certification
- `GET /certifications/{id}` - Get a certification by ID

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

## Test

```bash
pytest test_main.py
```
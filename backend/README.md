# Bridge Connector Service

FastAPI backend that stores configurations for connections to relational
databases (Postgres, MySQL, Oracle) and external REST APIs.

## Requirements

- Python 3.12+
- Poetry 1.6+

## Setup

```bash
poetry install
poetry run uvicorn app.main:app --reload
```

## API Overview

- `POST /connections/databases` — create DB connection (host, port, login, password)
- `GET /connections/databases` — list DB connections
- `POST /connections/apis` — create API connector (endpoints, headers, query params)
- Symmetric `GET/{id}`, `PUT/{id}`, `DELETE/{id}` exist for both DB and API connectors
- `GET /health` — healthcheck

Use the built-in Swagger UI at `/docs` for schemata and example payloads.



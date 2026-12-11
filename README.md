# Product Management REST API
[![Live API Demo](https://img.shields.io/badge/Live_API-Demo-success?style=for-the-badge)](https://product-management-api-69fg.onrender.com/docs)

A local REST API for managing products, built with Python, FastAPI, SQLAlchemy and SQLite.

## Business Objective

Provide a reliable backend for creating, inspecting, updating, searching and deleting products while keeping development and deployment local and offline-friendly.

## Features

- Product CRUD operations
- Search by product name
- Category and availability filters
- Offset/limit pagination
- Decimal-safe product prices
- Database constraints and Pydantic validation
- Consistent 404, 422 and 500 responses
- Swagger UI, ReDoc and OpenAPI documentation
- Isolated automated tests

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- SQLite
- SQLAlchemy 2.x
- Pydantic 2.x
- Pytest and HTTPX

## Architecture

```text
app/
  core/         Environment configuration
  database/     Engine, sessions and base model
  models/       SQLAlchemy entities
  schemas/      Pydantic request and response models
  repositories/ SQLAlchemy persistence operations
  services/     Business operations
  routers/      HTTP endpoints
  main.py       Application setup and error handlers
tests/          Isolated API tests
```

## Prerequisites

- Python 3.12 or a compatible supported Python version
- Git Bash, PowerShell or Windows Command Prompt
- Internet access only during dependency installation

## Windows Setup (Git Bash)

```bash
cd /c/path/to/product-management-api
python -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
```

PowerShell users can activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt users can activate it with:

```cmd
.venv\Scripts\activate.bat
```

## Environment Configuration

The application reads these settings:

| Variable | Default |
|---|---|
| `APP_NAME` | `Product Management API` |
| `DATABASE_URL` | `sqlite:///./products.db` |
| `API_V1_PREFIX` | `/api/v1` |
| `DEBUG` | `false` |

Copy `.env.example` to `.env` to customize them.

## Database Initialization

SQLite is persistent and stored in `products.db` at the project root. Tables are created automatically when the application starts.

## Start the API

```bash
python -m uvicorn app.main:app --reload
```

Open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI: http://127.0.0.1:8000/openapi.json

## API Endpoints

| Method | Path | Status |
|---|---|---|
| POST | `/api/v1/products` | 201 |
| GET | `/api/v1/products` | 200 |
| GET | `/api/v1/products/{product_id}` | 200 |
| PUT | `/api/v1/products/{product_id}` | 200 |
| PATCH | `/api/v1/products/{product_id}` | 200 |
| DELETE | `/api/v1/products/{product_id}` | 204 |

List query parameters:

- `search`: partial product-name match
- `category`: exact category match
- `is_available`: `true` or `false`
- `skip`: offset, default `0`
- `limit`: page size, default `100`, maximum `1000`

## Example Request

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Mechanical Keyboard",
    "description": "Compact 75 percent keyboard",
    "price": "89.99",
    "category": "Electronics",
    "stock_quantity": 15,
    "is_available": true
  }'
```

Example response:

```json
{
  "name": "Mechanical Keyboard",
  "description": "Compact 75 percent keyboard",
  "price": "89.99",
  "category": "Electronics",
  "stock_quantity": 15,
  "is_available": true,
  "id": 1,
  "created_at": "2026-12-11T12:00:00",
  "updated_at": "2026-12-11T12:00:00"
}
```

Update an example:

```bash
curl -X PATCH "http://127.0.0.1:8000/api/v1/products/1" \
  -H "Content-Type: application/json" \
  -d '{"stock_quantity": 8}'
```

Delete an example:

```bash
curl -X DELETE "http://127.0.0.1:8000/api/v1/products/1"
```

## Automated Tests

```bash
python -m pytest -q
```

Tests use an isolated in-memory SQLite database and do not modify `products.db`.

## Git Bash Notes

Use forward-slash paths in Git Bash, for example `/c/Users/name/project`. If `python` is unavailable, use `py -3.12` where the standard Windows Python launcher is installed.

## Known Limitations

- SQLite is intended for local and small workloads.
- No authentication or authorization is included.
- The initial MVP has no migrations or pagination metadata.
- Concurrent high-write production workloads require another database.

## Future Improvements

- Alembic migrations
- Authentication and role-based authorization
- Cursor or metadata-based pagination
- Structured audit logs
- Product image storage
- Docker deployment

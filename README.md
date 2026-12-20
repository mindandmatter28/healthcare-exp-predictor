# healthcare-exp-predictor

Healthcare expense predictor, built with FastAPI.

## Setup

```
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Interactive docs: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | health check |
| GET | `/customers` | list customers |
| GET | `/customers/{id}` | get one customer (404 if missing) |
| POST | `/customers` | create a customer (201, 409 on duplicate email) |
| PUT | `/customers/{id}` | partial update (404 if missing, 409 on duplicate email) |
| DELETE | `/customers/{id}` | delete a customer (204, 404 if missing) |

Customer fields: `name`, `email`, `age`, `smoker`, `region`.

## Project layout

```
app/
  main.py            FastAPI app and router registration
  routers/           health.py, customers.py
  schemas/           customer.py (Pydantic models)
  repositories/      customer_repo.py (reads and writes the JSON file)
  data/              customers.json (mock data)
```

Customer data is mock JSON stored in `app/data/customers.json`. Changes are written back to that file.

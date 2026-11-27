# Student API (FastAPI)

A small REST API for managing student records, built with FastAPI and Pydantic. It was the first assignment of a Systems Integration course and demonstrates the four CRUD operations over HTTP.

> **Status:** learning project. Data is kept in memory (a Python dictionary), so it resets when the server restarts. There is no database or authentication.

## Student model

| Field | Type | Meaning |
|---|---|---|
| `nama` | string | name |
| `alamat` | string | address |
| `ipk` | float | GPA |
| `semester` | integer | semester |
| `hobi` | string | hobby |

## Endpoints

| Method | Path | Action |
|---|---|---|
| GET | `/` | health message |
| POST | `/students/{student_id}` | create a student |
| GET | `/students/{student_id}` | read a student (404 if missing) |
| PUT | `/students/{student_id}` | update a student |
| DELETE | `/students/{student_id}` | delete a student |

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive Swagger UI, where you can try every endpoint.

## Example

```bash
curl -X POST http://127.0.0.1:8000/students/1 \
  -H "Content-Type: application/json" \
  -d '{"nama":"Budi","alamat":"Salatiga","ipk":3.6,"semester":3,"hobi":"Coding"}'
```

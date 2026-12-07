# Job Feed Search API

A lightweight Python backend that cleans and searches job listings, with a focus on fresher-friendly opportunities. Built using **Python, FastAPI, and JSON**.

## Live Demo

- **Live API:** https://beep-job-feed-api.onrender.com
- **API Documentation:** https://beep-job-feed-api.onrender.com/docs

## Features

- Normalizes city names and handles common aliases (e.g. Bangalore → Bengaluru).
- Parses experience ranges correctly to identify fresher-friendly roles.
- Removes duplicate job listings using normalized company, title, and city values.
- Filters jobs by city and role keyword.
- Supports optional fresher-only filtering.
- Returns results sorted by posting date, newest first.
- Exposes a REST API with interactive Swagger documentation.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- JSON

## Project Structure

```text
beep-engineering-task/
├── api.py
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── tests/
│   └── test_feed.py
├── NOTES.md
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/pranathivanga/beep-engineering-task.git
cd beep-engineering-task
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the API locally

```bash
python -m uvicorn api:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### 4. Explore API documentation

Open `http://127.0.0.1:8000/docs` to explore and test the endpoints using Swagger UI.

## API Endpoints

### Health / Welcome

`GET /`

Returns a welcome message and documentation link.

### Search Jobs

`GET /jobs`

| Query Parameter | Description | Default |
|---|---|---|
| `city` | Filter by city | None |
| `q` | Search job titles by keyword | None |
| `fresher_only` | Return fresher-friendly roles only | `true` |

**Example requests**

```http
GET /jobs
GET /jobs?city=Pune
GET /jobs?q=analyst
GET /jobs?city=Pune&q=analyst
GET /jobs?fresher_only=false
```

Results include a count and matching job listings, sorted by posting date in descending order.

## Running Tests

```bash
python -m pytest -q
```

## Implementation Notes

See [NOTES.md](NOTES.md) for a concise summary of the fixes and engineering decisions.

---

**Note:** The job listings in the included JSON dataset are fictional and intended for demonstration and testing purposes.

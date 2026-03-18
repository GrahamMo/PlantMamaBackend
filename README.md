## Repository Setup and Development

This project uses Poetry for dependency management and virtual environment handling.
The project requires Python 3.13 or newer.

### 1) Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install Poetry

```bash
pip3 install poetry
```

### 3) Install project dependencies

```bash
poetry install
```

### 4) Start MongoDB

This API expects MongoDB to be running locally at `mongodb://localhost:27017`.
Start your local MongoDB service before running the API.

### 5) Run the project

```bash
poetry run uvicorn plantmama_backend.api.app:app --reload
```
```
poetry run uvicorn plantmama_backend.api.app:app --host 0.0.0.0 --port 8000 --reload
```

### 6) API docs and OpenAPI spec

Once the server is running, you can view:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

### Adding dependencies

Do not use `pip install` directly for project dependencies. Use Poetry:

```bash
poetry add <package-name>
```

For development-only dependencies:

```bash
poetry add <package-name> --group dev
```
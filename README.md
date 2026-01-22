## Repository Setup and Development

This project uses Poetry for dependency management and virtual environment handling.

### 1. Environment Initialization
If you are setting up the project for the first time, run:
```bash
poetry install
```

### 2. Activating the Environment
To run commands within the project's virtual environment run:
```bash
poetry run
```

### 3. Adding New Dependencies
Do not use pip install. Use Poetry to ensure the pyproject.toml and poetry.lock files stay in sync.

Standard Dependencies:

```bash
poetry add <package-name>
Development-only Dependencies (Testing, Linting):
```
```bash
poetry add <package-name> --group dev
```

### 4. Running the Application
The application is launched using Uvicorn. The --reload flag is recommended for local development to automatically restart the server when code changes are detected.

```bash
poetry run uvicorn plantmama_backend.api.app:app --reload
```
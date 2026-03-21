# second-brain

## Installation

Clone the repository and install dependencies:

```bash
uv sync
```

## Usage

Via the CLI entrypoint:

```bash
uv run second_brain                          # production defaults
uv run --env-file .env second_brain          # dev settings
```

Or as a Python module:

```bash
uv run python -m second_brain
```

## Environment Variables

Set environment variables via `.env` file (copy `.env.example` to `.env`):

| Variable    | Default    | Description                          |
|-------------|------------|--------------------------------------|
| `LOG_LEVEL` | `INFO`     | Console log level (DEBUG, INFO, …)   |
| `LOG_FILE`  | `app.log`  | Path to the log file                 |

When developing, run with `uv run --env-file .env second_brain` to load dev defaults (which set `LOG_LEVEL=DEBUG` for verbose console output).

## Testing

Run the test suite:

```bash
uv run pytest
```

Run tests with coverage report:

```bash
uv run pytest --cov
```

## Documentation

Preview documentation locally:

```bash
uv run python scripts/serve_docs.py
```

Build static documentation:

```bash
uv run mkdocs build
```

# Temporal Worker Versioning Demo (Python)

Demonstrates Temporal Worker Versioning with PINNED behavior: v1 and v2 workflows coexist simultaneously, and Temporal automatically routes each workflow execution to the correct worker version. No patches needed for breaking changes.

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- [Temporal CLI](https://docs.temporal.io/cli)

## Setup

```bash
# Install dependencies
uv sync --all-groups

# Start Temporal dev server
temporal server start-dev
```

## Run the Demo

See [DEMO-SCRIPT.md](DEMO-SCRIPT.md) for the full narrated demo script.

## Development

```bash
uv run nox -s pre_commit   # lint, format, typecheck, tests
uv run pytest tests/ -v     # tests only
```

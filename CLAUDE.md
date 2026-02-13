# CLAUDE.md

## Dev Commands

```bash
uv sync --all-groups          # install deps
uv run nox -s pre_commit      # lint + format + typecheck + tests
uv run nox -s tests           # tests only
uv run nox -s lint            # ruff check
uv run nox -s format          # ruff format
uv run nox -s typecheck       # mypy
uv run pytest tests/ -v       # quick test run
```

## Run Demo

```bash
# Terminal 1: start v1 worker
uv run scripts/worker_v1.py

# Terminal 2: promote v1, start workflow
temporal worker deployment set-current-version --deployment-name order-processing --build-id 1.0
uv run scripts/starter.py

# Terminal 3: start v2 worker
uv run scripts/worker_v2.py

# Terminal 2: promote v2, start another workflow
temporal worker deployment set-current-version --deployment-name order-processing --build-id 2.0
uv run scripts/starter.py

# Check deployment status
temporal worker deployment describe --name order-processing
```

## Architecture

- `versioning_demo/` - package: activities, workflow_v1 (PINNED), workflow_v2 (PINNED, breaking changes)
- `scripts/` - worker_v1 (build_id="1.0"), worker_v2 (build_id="2.0"), starter (version-agnostic)
- Both workflows share name `"OrderWorkflow"` - Temporal routes to correct worker version
- Task queue: `versioning-demo`, deployment: `order-processing`

# Worker Versioning Demo Script

## TL;DR

```bash
# Setup
temporal server start-dev
uv sync --all-groups

# 1. Start v1 worker
uv run scripts/worker_v1.py

# 2. Promote v1
temporal worker deployment set-current-version \
  --deployment-name order-processing --build-id 1.0

# 3. Start a workflow (runs on v1)
uv run scripts/starter.py

# 4. Start v2 worker (new terminal, keep v1 running)
uv run scripts/worker_v2.py

# 5. Promote v2
temporal worker deployment set-current-version \
  --deployment-name order-processing --build-id 2.0

# 6. Start another workflow (runs on v2)
uv run scripts/starter.py

# 7. Check deployment status
temporal worker deployment describe --name order-processing

# 8. List workflows by version
temporal workflow list --query "TemporalWorkerDeploymentVersion = 'order-processing:1.0'"
temporal workflow list --query "TemporalWorkerDeploymentVersion = 'order-processing:2.0'"
```

---

## Full Demo Script

### Step 1: Start the v1 worker

**Run:**
```bash
uv run scripts/worker_v1.py
```

**Say:** "Here's our v1 worker. It registers OrderWorkflow v1 which processes orders in a loop every 30 seconds. Let's get it running."

**Show:** Worker startup log. See `scripts/worker_v1.py` (build ID declared at line 42, workflow registered at line 38).

**Key point:** Worker declares its build ID ("1.0") and deployment name on startup.

---

### Step 2: Promote v1 to current

**Run:**
```bash
temporal worker deployment set-current-version \
  --deployment-name order-processing --build-id 1.0
```

**Say:** "The worker is polling but Temporal won't route anything to it until we promote it. This tells Temporal: new workflows should go to version 1.0."

**Key point:** Versions must be explicitly promoted - just starting a worker isn't enough.

---

### Step 3: Start a workflow

**Run:**
```bash
uv run scripts/starter.py
```

**Say:** "Notice the starter has zero version awareness. It just says 'start OrderWorkflow'. Temporal figures out which worker to route it to." See `scripts/starter.py` (lines 16-20 — no version info, just workflow name and task queue).

**Show:** Worker v1 terminal showing cyan `[v1] Processing order...` output every 30s.

**Key point:** Version-agnostic clients. Routing is Temporal's job.

---

### Step 4: Show in the UI

**Show:** Open http://localhost:8233, find the running workflow.

**Say:** "You can see the workflow is assigned to build ID 1.0. It'll keep running on v1 for 5 minutes."

**Key point:** Build ID assignment is visible in the UI.

---

### Step 5: Show v2 code (optional)

**Show files:**
- `versioning_demo/workflow_v2.py` — compare with `versioning_demo/workflow_v1.py`
  - Breaking change #1: `validate_order` activity added before each process step (line 29-32)
  - Breaking change #2: `process_order_v2` replaces `process_order`, different signature (lines 34-38)
- `versioning_demo/activities.py` — v2 activities at lines 16-29

**Say:** "Now let's look at v2. Two breaking changes: we added a validate_order step before every process step, and we swapped process_order for process_order_v2 with a different signature. If we tried to replay v1 workflows on this code, it would fail. But with PINNED versioning, we don't need to worry about that."

**Key point:** Breaking changes are fine because PINNED workflows stay on their original version.

---

### Step 6: Start v2 worker

**Run (new terminal):**
```bash
uv run scripts/worker_v2.py
```

**Say:** "Starting v2 alongside v1. Both workers are running simultaneously - this is what Temporal calls a 'rainbow deployment'."

**Show:** Both worker terminals side by side. See `scripts/worker_v2.py` (build ID "2.0" at line 42, v2 workflows/activities at lines 38-39).

**Key point:** Multiple worker versions coexist. No need to stop v1.

---

### Step 7: Promote v2 to current

**Run:**
```bash
temporal worker deployment set-current-version \
  --deployment-name order-processing --build-id 2.0
```

**Say:** "Now v2 is current. New workflows go to v2, but existing v1 workflows keep running on v1."

**Key point:** Promoting a new version doesn't affect in-flight workflows.

---

### Step 8: Verify v1 still running

**Show:** Worker v1 terminal still printing cyan `[v1] Processing order...`.

**Say:** "v1 is still happily processing. It has no idea v2 exists. Temporal routes its tasks to the v1 worker because it's pinned."

**Key point:** PINNED means pinned. The workflow completes on the version where it started.

---

### Step 9: Start another workflow

**Run:**
```bash
uv run scripts/starter.py
```

**Say:** "Same starter script, same command. But this workflow goes to v2."

**Show:** Worker v2 terminal showing magenta `[v2] Validating order...` then green `[v2] Processing order (enhanced)...`.

**Key point:** Temporal routes new workflows to the current version automatically.

---

### Step 10: Check deployment status

**Run:**
```bash
temporal worker deployment describe --name order-processing
```

**Say:** "Here's the deployment view. Version 1.0 shows as 'Draining' - it still has active workflows. Version 2.0 is 'Current'. Once all v1 workflows complete, 1.0 will be fully drained and you can safely decommission that worker."

**Key point:** Drainage tracking tells you when it's safe to shut down old versions.

---

### Step 11: List workflows by version

**Run:**
```bash
temporal workflow list --query "TemporalWorkerDeploymentVersion = 'order-processing:1.0'"
temporal workflow list --query "TemporalWorkerDeploymentVersion = 'order-processing:2.0'"
```

**Say:** "You can query workflows by version. This is useful for monitoring drainage."

**Key point:** Build ID assignment is queryable. The format is `DeploymentName:BuildID`.

---

### Step 12: Wrap up

**Say:** "To recap: we deployed v2 with breaking changes, zero downtime, no patches. Temporal handled the routing. v1 workflows drain naturally. Once drained, shut down the v1 worker. That's worker versioning."

**Key point:** No patches, no feature flags, no careful ordering. Just deploy and promote.

---

## Resetting State

To run the demo again from scratch:

1. Stop all workers (Ctrl-C in each terminal)
2. Restart the Temporal dev server (Ctrl-C, then `temporal server start-dev`)

The dev server uses in-memory storage by default, so restarting it wipes all deployment metadata, workflow history, and version promotions — giving you a completely clean slate.

> **Note:** There are CLI commands to delete versions and deployments (`temporal worker deployment delete-version`, `temporal worker deployment delete`), but they have ordering constraints (can't delete current version, can't delete while draining, can't delete deployment with versions). Restarting the server is simpler.

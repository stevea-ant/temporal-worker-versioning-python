"""Version-agnostic workflow starter."""

import asyncio
import uuid

from temporalio.client import Client

TASK_QUEUE = "versioning-demo"


async def main() -> None:
    """Start an OrderWorkflow (version-agnostic)."""
    client = await Client.connect("localhost:7233")

    wf_id = f"demo-{uuid.uuid4().hex[:8]}"
    await client.start_workflow(
        "OrderWorkflow",
        id=wf_id,
        task_queue=TASK_QUEUE,
    )
    print(f"Started workflow: {wf_id}")


if __name__ == "__main__":
    asyncio.run(main())

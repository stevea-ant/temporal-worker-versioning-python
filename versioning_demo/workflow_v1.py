"""OrderWorkflow v1 - PINNED versioning, loops for 5 minutes."""

import asyncio
from datetime import timedelta

from temporalio import common, workflow

with workflow.unsafe.imports_passed_through():
    from versioning_demo.activities import process_order


@workflow.defn(
    name="OrderWorkflow", versioning_behavior=common.VersioningBehavior.PINNED
)
class OrderWorkflowV1:
    """V1 order workflow. Calls process_order("v1") every 30s for 5 minutes."""

    @workflow.run
    async def run(self) -> str:
        workflow.logger.info("OrderWorkflow v1 started")
        duration_ns = 5 * 60 * 1_000_000_000  # 5 minutes
        start_ns = workflow.time_ns()
        iteration = 0

        while workflow.time_ns() - start_ns < duration_ns:
            iteration += 1
            await workflow.execute_activity(
                process_order,
                "v1",
                start_to_close_timeout=timedelta(seconds=10),
            )
            # Don't sleep after the last iteration
            if workflow.time_ns() - start_ns < duration_ns:
                await asyncio.sleep(30)

        workflow.logger.info(
            "OrderWorkflow v1 completed after %d iterations", iteration
        )
        return f"v1 completed: {iteration} iterations"

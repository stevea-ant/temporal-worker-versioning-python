"""Tests for versioning demo activities and workflows."""

from temporalio.testing import WorkflowEnvironment
from temporalio.worker import UnsandboxedWorkflowRunner, Worker

from versioning_demo.activities import process_order, process_order_v2, validate_order
from versioning_demo.workflow_v1 import OrderWorkflowV1
from versioning_demo.workflow_v2 import OrderWorkflowV2

TASK_QUEUE = "test-versioning"


async def test_process_order() -> None:
    """process_order returns expected string."""
    result = await process_order("v1")
    assert result == "processed by v1"


async def test_validate_order() -> None:
    """validate_order returns 'validated'."""
    result = await validate_order()
    assert result == "validated"


async def test_process_order_v2() -> None:
    """process_order_v2 returns expected string with order_id."""
    result = await process_order_v2("order-123")
    assert result == "processed-v2: order-123"


async def test_workflow_v1() -> None:
    """OrderWorkflowV1 completes with time-skipping."""
    async with await WorkflowEnvironment.start_time_skipping() as env:
        async with Worker(
            env.client,
            task_queue=TASK_QUEUE,
            workflows=[OrderWorkflowV1],
            activities=[process_order],
            workflow_runner=UnsandboxedWorkflowRunner(),
        ):
            result = await env.client.execute_workflow(
                OrderWorkflowV1.run,
                id="test-v1",
                task_queue=TASK_QUEUE,
            )
            assert "v1 completed" in result
            assert "iterations" in result


async def test_workflow_v2() -> None:
    """OrderWorkflowV2 completes with time-skipping."""
    async with await WorkflowEnvironment.start_time_skipping() as env:
        async with Worker(
            env.client,
            task_queue=TASK_QUEUE,
            workflows=[OrderWorkflowV2],
            activities=[validate_order, process_order_v2],
            workflow_runner=UnsandboxedWorkflowRunner(),
        ):
            result = await env.client.execute_workflow(
                OrderWorkflowV2.run,
                id="test-v2",
                task_queue=TASK_QUEUE,
            )
            assert "v2 completed" in result
            assert "iterations" in result

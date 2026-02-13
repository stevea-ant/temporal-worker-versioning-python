"""Activity definitions for the worker versioning demo."""

from rich.console import Console
from temporalio import activity

console = Console()


@activity.defn
async def process_order(version: str) -> str:
    """V1 order processing activity."""
    console.print("[bold cyan][v1] Processing order...[/bold cyan]")
    return f"processed by {version}"


@activity.defn
async def validate_order() -> str:
    """V2 validation activity - new step that doesn't exist in v1."""
    console.print("[bold magenta][v2] Validating order...[/bold magenta]")
    return "validated"


@activity.defn
async def process_order_v2(order_id: str) -> str:
    """V2 order processing activity - different signature from v1."""
    console.print(
        f"[bold green][v2] Processing order (enhanced): {order_id}[/bold green]"
    )
    return f"processed-v2: {order_id}"

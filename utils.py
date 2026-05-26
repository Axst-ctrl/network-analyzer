from rich.console import Console

console = Console()


def success(message):
    console.print(f"[bold green]{message}[/bold green]")


def error(message):
    console.print(f"[bold red]{message}[/bold red]")

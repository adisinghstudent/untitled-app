import typer
from rich.console import Console
from rich.panel import Panel
from typing import Optional
from untitled_app import __version__, setup_logging
import logging

app = typer.Typer(
    name="untitled-app",
    help="A professional, modular Python CLI application built with Typer and Rich.",
    add_completion=False,
)
console = Console()

def version_callback(value: bool):
    if value:
        console.print(f"[bold green]untitled-app[/bold green] version: {__version__}")
        raise typer.Exit()

@app.callback()
def main(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        help="Show the version and exit.",
        callback=version_callback,
        is_eager=True,
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-V",
        help="Enable verbose debugging output.",
    ),
):
    """
    Main entrypoint command-line callback. Sets up loggers and formats output.
    """
    if verbose:
        setup_logging(logging.DEBUG)
        logging.getLogger("untitled_app").debug("Verbose debug logging enabled.")
    else:
        setup_logging(logging.INFO)

@app.command()
def hello(
    name: str = typer.Argument("World", help="The name of the entity to greet."),
    uppercase: bool = typer.Option(False, "--uppercase", "-u", help="Display the greeting in uppercase."),
):
    """
    Say hello with customizable options and a gorgeous Rich UI wrapper.
    """
    greeting = f"Hello, {name}!"
    if uppercase:
        greeting = greeting.upper()
    
    console.print(
        Panel(
            f"[bold cyan]{greeting}[/bold cyan]\n\nWelcome to your new [bold gold1]Python App[/bold gold1] built by [bold]Ara[/bold]!",
            title="[bold green]Success[/bold green]",
            subtitle="untitled-app",
            expand=False,
        )
    )

if __name__ == "__main__":
    app()

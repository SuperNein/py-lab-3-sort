from contextlib import contextmanager
from typing import Type, Tuple

import typer
from typer import Context


CLI_ERRORS: Tuple[Type[Exception], ...] = (
    ValueError,
    TypeError,
    OSError,
    IOError,
    KeyError,
    RuntimeError,
    IndexError,
)

@contextmanager
def cli_error_handler(
        ctx: Context,
        error_types: Tuple[Type[Exception], ...] = CLI_ERRORS,
):
    """Context manager for CLI errors handling."""
    try:
        yield
    except tuple(error_types) as e:
        name = ctx.command.name if ctx else "CONTEXT_ERROR"
        typer.echo(f"{name}: {e}")
        raise typer.Exit(code=1)

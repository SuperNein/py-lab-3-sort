import logging
import os
from shlex import split as shlex_split

import typer
from typer import Typer, Context

from src.common.config import LOGGING_CONFIG
from src.dependencies.container import Container
from src.services.console import ConsoleService

_logger = None
_container = None

app = Typer()


def get_container() -> Container:
    """
    Return global container object if initialized.
    :return: global container object
    """
    global _container
    if not isinstance(_container, Container):
        raise RuntimeError("DI container is not initialized")
    return _container


def init_container() -> None:
    """
    Initialize global logger and container object if not initialized.
    :return:   None
    """
    global _logger, _container
    if not isinstance(_container, Container):
        logging.config.dictConfig(LOGGING_CONFIG)
        _logger = logging.getLogger(__name__)
        _container = Container(console_service=ConsoleService(logger=_logger))


@app.callback()
def main(ctx: Context) -> None:
    """
    Initialize and push di container from global to typer context object.
    :param ctx:   typer context object for set di container
    :return:   None
    """
    init_container()
    ctx.obj = _container


@app.command()
def run(ctx: Context) -> None:
    """
    Run an interactive session. Use `exit` to leave.
    """
    typer.echo(">>> Start the interactive session")

    while (user_input:=typer.prompt(">>>", prompt_suffix=" ")) != "exit":
        command = shlex_split(user_input)
        try:
            app(command)
        except SystemExit:
            pass


@app.command("exit")
def exit_cmd(
        ctx: Context,
) -> None:
    """
    Exit an interactive session.
    """
    pass


if __name__ == "__main__":
    app()

import logging
import sys
from shlex import split as shlex_split
from typing import List

import typer
from typer import Typer, Context

from src.common.config import LOGGING_CONFIG
from src.dependencies.container import Container
from src.enums.stack_actions import StackActions
from src.services.stack import Stack
from src.services.console import ConsoleService
from src.services.cli_errors import cli_error_handler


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
    global _container
    if not isinstance(_container, Container):
        logging.config.dictConfig(LOGGING_CONFIG)
        logger = logging.getLogger(__name__)
        stack = Stack()

        _container = Container(
            console_service=ConsoleService(logger=logger, stack=stack),
        )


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


@app.command()
def fact(
        ctx: Context,
        num: int = typer.Argument(
            ..., help="Positive number or 0"
        ),
        recursive: bool = typer.Option(
            False, "-r", help="Find factorial recursively"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Find the factorial of a given non-negative int.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.fact(num, recursive, time)
        sys.stdout.write(data)


@app.command()
def fibo(
        ctx: Context,
        num: int = typer.Argument(
            ..., help="Positive number or 0"
        ),
        recursive: bool = typer.Option(
            False, "-r", help="Find fibonacci number recursively"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Find the non-negative int fibonacci number.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.fibo(num, recursive, time)
        sys.stdout.write(data)


@app.command()
def bubble(
        ctx: Context,
        nums: List[int] = typer.Argument(
            ..., help="Integers for sorting"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using bubble sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.bubble(nums, time)
        sys.stdout.write(data)


@app.command()
def quick(
        ctx: Context,
        nums: List[int] = typer.Argument(
            ..., help="Integers for sorting"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using quick sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.quick(nums, time)
        sys.stdout.write(data)


@app.command()
def count(
        ctx: Context,
        nums: List[int] = typer.Argument(
            ..., help="Integers for sorting"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using count sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.count(nums, time)
        sys.stdout.write(data)


@app.command()
def radix(
        ctx: Context,
        nums: List[int] = typer.Argument(
            ..., help="Integers for sorting"
        ),
        base: int = typer.Option(
            10, "--base", "-b", help="Base number"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using radix sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.radix(nums, base, time)
        sys.stdout.write(data)


@app.command()
def bucket(
        ctx: Context,
        nums: List[float] = typer.Argument(
            ..., help="Floats in range [0, 1) for sorting"
        ),
        buckets: int | None = typer.Option(
            None, "--buckets", "-b", help="Number of buckets"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using bucket sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.bucket(nums, buckets, time)
        sys.stdout.write(data)


@app.command()
def heap(
        ctx: Context,
        nums: List[int] = typer.Argument(
            ..., help="Integers for sorting"
        ),
        time: bool = typer.Option(
            False, "-t", "--time", help="Time of algorithm working"
        ),
) -> None:
    """
    Sort integers using heap sort.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.heap(nums, time)
        sys.stdout.write(data)


@app.command()
def stack(
        ctx: Context,
        action: StackActions = typer.Argument(
            None, help="Action with stack"
        ),
        push: int = typer.Option(
            None, "-p", "--push", help="Integer to push to stack"
        ),
) -> None:
    """
    Actions with stack. Only in interactive mode.
    """
    with cli_error_handler(ctx):
        container: Container = get_container()
        data = container.console_service.stack(action, push)
        sys.stdout.write(data)


if __name__ == "__main__":
    app()

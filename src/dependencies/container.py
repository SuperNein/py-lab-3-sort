from dataclasses import dataclass
from logging import Logger

from src.services.base import ConsoleServiceBase


@dataclass
class Container:
    console_service: ConsoleServiceBase

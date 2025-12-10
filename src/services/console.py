from logging import Logger

from src.services.base import ConsoleServiceBase


class ConsoleService(ConsoleServiceBase):
    def __init__(self, logger: Logger):
        self._logger = logger

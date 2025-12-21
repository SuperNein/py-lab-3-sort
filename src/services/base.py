from abc import ABC, abstractmethod


class ConsoleServiceBase(ABC):
    @abstractmethod
    def fact(
            self,
            num: int,
            is_recursive: bool,
    ) -> str: ...

    @abstractmethod
    def fibo(
            self,
            num: int,
            is_recursive: bool,
    ) -> str: ...

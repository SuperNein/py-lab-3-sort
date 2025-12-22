from abc import ABC, abstractmethod
from typing import List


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

    @abstractmethod
    def bubble(
            self,
            lst: List[int],
    ) -> str: ...

    @abstractmethod
    def quick(
            self,
            lst: List[int],
    ) -> str: ...

    @abstractmethod
    def count(
            self,
            lst: List[int],
    ) -> str: ...

    @abstractmethod
    def radix(
            self,
            lst: List[int],
            base: int,
    ) -> str: ...

    @abstractmethod
    def bucket(
            self,
            lst: List[float],
            buckets: int | None,
    ) -> str: ...

    @abstractmethod
    def heap(
            self,
            lst: List[int],
    ) -> str: ...

from abc import ABC, abstractmethod
from typing import List, Literal

from src.enums.stack_actions import StackActions


class ConsoleServiceBase(ABC):
    @abstractmethod
    def fact(
            self,
            num: int,
            is_recursive: bool,
            time: bool,
    ) -> str: ...

    @abstractmethod
    def fibo(
            self,
            num: int,
            is_recursive: bool,
            time: bool,
    ) -> str: ...

    @abstractmethod
    def bubble(
            self,
            lst: List[int],
            time: bool,
    ) -> str: ...

    @abstractmethod
    def quick(
            self,
            lst: List[int],
            time: bool,
    ) -> str: ...

    @abstractmethod
    def count(
            self,
            lst: List[int],
            time: bool,
    ) -> str: ...

    @abstractmethod
    def radix(
            self,
            lst: List[int],
            base: int,
            time: bool,
    ) -> str: ...

    @abstractmethod
    def bucket(
            self,
            lst: List[float],
            buckets: int | None,
            time: bool,
    ) -> str: ...

    @abstractmethod
    def heap(
            self,
            lst: List[int],
            time: bool,
    ) -> str: ...

    @abstractmethod
    def stack(
            self,
            num: int | None,
            action: Literal[
                StackActions.push,
                StackActions.pop,
                StackActions.peek,
                StackActions.is_empty,
                StackActions.len,
                StackActions.min,
            ],
    ) -> str: ...

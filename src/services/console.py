from logging import Logger
from typing import List, Literal, Any, Callable

from src.enums.stack_actions import StackActions
from src.services.base import ConsoleServiceBase
from src.common.constants import MATH_FUNCS_NUM_LIMIT
from src.services import math_funcs, sort_funcs
from src.services.stack import Stack
from src.services.benchmark import timeit_once


class ConsoleService(ConsoleServiceBase):
    def __init__(self, logger: Logger):
        self._logger = logger
        self._stack: Stack = Stack()

    def _execute_with_timing(
            self,
            func: Callable,
            *args,
            time: bool = False,
            log_message: str = "",
    ) -> Any:
        if time:
            self._logger.info("<time> " + log_message)
            res = timeit_once(func, *args)
        else:
            self._logger.info(log_message)
            res = func(*args)
        return res

    def _normalize_return(self, out: str = "", time: bool = False):
        return out + " ms" * time + "\n"


    def fact(
            self,
            num: int,
            is_recursive: bool,
            time: bool,
    ) -> str:
        if num < 0:
            self._logger.error(f"Entered negative number for factorial: {num}")
            raise ValueError('number must be positive or 0')

        if num > MATH_FUNCS_NUM_LIMIT:
            self._logger.error(f"Number for factorial bigger than limit: {num} > {MATH_FUNCS_NUM_LIMIT}")
            raise ValueError('number too big')

        if is_recursive:
            res = self._execute_with_timing(
                math_funcs.factorial_recursive,
                num,
                time=time,
                log_message=f"Find factorial of number {num} recursively",
            )
        else:
            res = self._execute_with_timing(
                math_funcs.factorial,
                num,
                time=time,
                log_message=f"Find factorial of number {num}",
            )

        return self._normalize_return(str(res), time)


    def fibo(
            self,
            num: int,
            is_recursive: bool,
            time: bool,
    ) -> str:
        if num < 0:
            self._logger.error(f"Entered negative number for fibonacci: {num}")
            raise ValueError('number must be positive or 0')

        if num > MATH_FUNCS_NUM_LIMIT:
            self._logger.error(f"Number for fibonacci bigger than limit: {num} > {MATH_FUNCS_NUM_LIMIT}")
            raise ValueError('number too big')

        if is_recursive:
            res = self._execute_with_timing(
                math_funcs.fibo_recursive,
                num,
                time=time,
                log_message=f"Find fibonacci of number {num} recursively",
            )
        else:
            res = self._execute_with_timing(
                math_funcs.fibo,
                num,
                time=time,
                log_message=f"Find fibonacci of number {num}",
            )

        return self._normalize_return(str(res), time)


    def bubble(
            self,
            lst: List[int],
    ) -> str:
        result = sort_funcs.bubble_sort(lst)
        self._logger.info(f"Sort {lst} using bubble sort")
        return " ".join([str(x) for x in result]) + "\n"


    def quick(
            self,
            lst: List[int],
    ) -> str:
        result = sort_funcs.quick_sort(lst)
        self._logger.info(f"Sort {lst} using quick sort")
        return " ".join([str(x) for x in result]) + "\n"


    def count(
            self,
            lst: List[int],
    ) -> str:
        result = sort_funcs.counting_sort(lst)
        self._logger.info(f"Sort {lst} using counting sort")
        return " ".join([str(x) for x in result]) + "\n"


    def radix(
            self,
            lst: List[int],
            base: int,
    ) -> str:
        result = sort_funcs.radix_sort(lst, base)
        self._logger.info(f"Sort {lst} using radix sort")
        return " ".join([str(x) for x in result]) + "\n"


    def bucket(
            self,
            lst: List[float],
            buckets: int | None,
    ) -> str:
        if any(not (0 <= x < 1) for x in lst):
            self._logger.error(f"One of element of {lst} not in range [0, 1)")
            raise ValueError("numbers for sorting not in range [0, 1)")

        result = sort_funcs.bucket_sort(lst, buckets)
        self._logger.info(f"Sort {lst} using bucket sort")
        return " ".join([str(x) for x in result]) + "\n"


    def heap(
            self,
            lst: List[int],
    ) -> str:
        result = sort_funcs.heap_sort(lst)
        self._logger.info(f"Sort {lst} using heap sort")
        return " ".join([str(x) for x in result]) + "\n"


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
    ) -> str:
        if isinstance(num, int):
            self._stack.push(num)

        match action:
            case StackActions.push:
                return ""

            case StackActions.pop:
                if self._stack.is_empty():
                    raise IndexError("stack is empty")
                return str(self._stack.pop()) + "\n"

            case StackActions.peek:
                if self._stack.is_empty():
                    raise IndexError("stack is empty")
                return str(self._stack.peek()) + "\n"

            case StackActions.is_empty:
                return str(self._stack.is_empty()) + "\n"

            case StackActions.len:
                return str(len(self._stack)) + "\n"

            case StackActions.min:
                if self._stack.is_empty():
                    raise IndexError("stack is empty")
                return str(self._stack.min()) + "\n"

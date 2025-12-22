from logging import Logger
from typing import List, Literal, Any, Callable

from src.enums.stack_actions import StackActions
from src.services.base import ConsoleServiceBase
from src.common.constants import MATH_FUNCS_NUM_LIMIT
from src.services import math_funcs, sort_funcs
from src.services.stack import Stack
from src.services.benchmark import timeit_once


class ConsoleService(ConsoleServiceBase):
    def __init__(
            self,
            logger: Logger,
            stack : Stack,
    ):
        self._logger = logger
        self._stack: Stack = stack

    def _execute_with_timing(
            self,
            func: Callable,
            *args,
            time: bool = False,
            log_message: str = "",
    ) -> Any:
        if time:
            res = timeit_once(func, *args)
            self._logger.info("<time> " + log_message)
        else:
            res = func(*args)
            self._logger.info(log_message)
        return res

    def _normalize_return(self, out: Any = "", time: bool = False):
        if isinstance(out, list):
            out = " ".join([str(x) for x in out])
        else:
            out = str(out)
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

        return self._normalize_return(res, time)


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

        return self._normalize_return(res, time)


    def bubble(
            self,
            lst: List[int],
            time: bool,
    ) -> str:
        res = self._execute_with_timing(
            sort_funcs.bubble_sort,
            lst,
            time=time,
            log_message=f"Sort {lst} using bubble sort",
        )
        return self._normalize_return(res, time)


    def quick(
            self,
            lst: List[int],
            time: bool,
    ) -> str:
        res = self._execute_with_timing(
            sort_funcs.quick_sort,
            lst,
            time=time,
            log_message=f"Sort {lst} using quick sort",
        )
        return self._normalize_return(res, time)


    def count(
            self,
            lst: List[int],
            time: bool,
    ) -> str:
        res = self._execute_with_timing(
            sort_funcs.counting_sort,
            lst,
            time=time,
            log_message=f"Sort {lst} using counting sort",
        )
        return self._normalize_return(res, time)


    def radix(
            self,
            lst: List[int],
            base: int,
            time: bool,
    ) -> str:
        res = self._execute_with_timing(
            sort_funcs.radix_sort,
            lst, base,
            time=time,
            log_message=f"Sort {lst} using radix sort",
        )
        return self._normalize_return(res, time)


    def bucket(
            self,
            lst: List[float],
            buckets: int | None,
            time: bool,
    ) -> str:
        if any(not (0 <= x < 1) for x in lst):
            self._logger.error(f"One of element of {lst} not in range [0, 1)")
            raise ValueError("numbers for sorting not in range [0, 1)")

        res = self._execute_with_timing(
            sort_funcs.bucket_sort,
            lst, buckets,
            time=time,
            log_message=f"Sort {lst} using bucket sort",
        )
        return self._normalize_return(res, time)


    def heap(
            self,
            lst: List[int],
            time: bool,
    ) -> str:
        res = self._execute_with_timing(
            sort_funcs.heap_sort,
            lst,
            time=time,
            log_message=f"Sort {lst} using heap sort",
        )
        return self._normalize_return(res, time)


    def stack(
            self,
            action: Literal[
                StackActions.pop,
                StackActions.peek,
                StackActions.is_empty,
                StackActions.len,
                StackActions.min,
            ] | None,
            num: int | None,
    ) -> str:
        if isinstance(num, int):
            self._stack.push(num)
            self._logger.info(f"Push {num} to stack")

        elif action is None:
            action = StackActions.peek

        match action:
            case None:
                return ""

            case StackActions.pop:
                if self._stack.is_empty():
                    self._logger.error(f"Tried to pop element from empty stack")
                    raise IndexError("stack is empty")

                res = self._stack.pop()
                self._logger.info(f"Pop {res} from stack")
                return self._normalize_return(res)

            case StackActions.peek:
                if self._stack.is_empty():
                    self._logger.error(f"Try to return peek element from empty stack")
                    raise IndexError("stack is empty")
                res = self._stack.peek()
                self._logger.info(f"Peek of stack: {res}")
                return self._normalize_return(res)

            case StackActions.is_empty:
                res = self._stack.is_empty()
                self._logger.info(f"Return is stack empty: {res}")
                return self._normalize_return(res)

            case StackActions.len:
                res = len(self._stack)
                self._logger.info(f"Return len of stack: {res}")
                return self._normalize_return(res)

            case StackActions.min:
                if self._stack.is_empty():
                    self._logger.error(f"Try to return min element from empty stack")
                    raise IndexError("stack is empty")
                res = self._stack.min()
                self._logger.info(f"Minimal element of stack: {res}")
                return self._normalize_return(res)

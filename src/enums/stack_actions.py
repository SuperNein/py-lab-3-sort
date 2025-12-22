from enum import Enum


class StackActions(str, Enum):
    # push = "push"
    pop = "pop"
    peek = "peek"
    is_empty = "is-empty"
    len = "len"
    min = "min"

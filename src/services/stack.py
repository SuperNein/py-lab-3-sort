class Stack:
    """Data structure"""
    def __init__(self):
        self.items = []
        self.min_stack = []

    def push(self, x: int) -> None:
        """
        Add x to the top of the stack.
        :param x:   element to add to the top of the stack
        :return:    None
        """
        if not isinstance(x, int):
            raise TypeError(f"Expected int, got {type(x)}")

        self.items.append(x)
        if not self.min_stack or x < self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self) -> int:
        """
        Remove and return the top item from the stack.
        :return:   top item from the stack
        """
        if self.items:
            val = self.items.pop()
            if val == self.min_stack[-1]:
                self.min_stack.pop()
            return val
        raise IndexError("stack is empty")

    def peek(self) -> int:
        """
        Return the top item from the stack.
        :return:   top item from the stack
        """
        if self.min_stack:
            return self.items[len(self.items) - 1]
        raise IndexError("stack is empty")

    def is_empty(self) -> bool:
        """
        Condition of stack
        :return:   true if stack is empty
        """
        return self.items == []

    def __len__(self) -> int:
        return len(self.items)

    def min(self) -> int:
        """
        Return minimum element in the stack.
        :return:   minimum element in the stack
        """
        if self.min_stack:
            return self.min_stack[-1]
        raise IndexError("stack is empty")

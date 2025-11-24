class Stack:
    """
    Optimized stack implementation using Python list.
    """

    def __init__(self):
        self._stack = []

    def push(self, item):
        """Push an item onto the stack."""
        self._stack.append(item)

    def pop(self):
        """Pop the top item from the stack. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._stack.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._stack[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._stack) == 0

    def size(self):
        """Return the current size of the stack."""
        return len(self._stack)

    def __str__(self):
        return str(self._stack)

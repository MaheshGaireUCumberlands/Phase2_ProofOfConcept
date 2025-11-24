import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.stack import Stack


def test_stack_operations():
    stack = Stack()
    
    # Test empty stack
    assert stack.is_empty() is True
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()

    # Test push and peek
    stack.push(10)
    assert stack.peek() == 10
    stack.push(20)
    assert stack.peek() == 20

    # Test pop
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty() is True


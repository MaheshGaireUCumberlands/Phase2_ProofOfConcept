import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.stack import Stack

def test_stack_push_pop():
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.pop() == 20
    assert s.pop() == 10
    with pytest.raises(IndexError):
        s.pop()  # popping from empty stack should raise IndexError

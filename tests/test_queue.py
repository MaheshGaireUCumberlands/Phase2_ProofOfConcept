import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.queue import Queue

def test_queue_operations():
    queue = Queue(capacity=5)

    # Test empty queue
    assert queue.is_empty() is True
    with pytest.raises(IndexError):
        queue.dequeue()
    with pytest.raises(IndexError):
        queue.peek()

    # Test enqueue and peek
    queue.enqueue(1)
    assert queue.peek() == 1
    queue.enqueue(2)
    assert queue.peek() == 1

    # Test dequeue
    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.is_empty() is True

    # Test overflow
    for i in range(5):
        queue.enqueue(i)
    with pytest.raises(OverflowError):
        queue.enqueue(10)
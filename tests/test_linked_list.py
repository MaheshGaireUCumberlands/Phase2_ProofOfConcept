import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.linked_list import LinkedList

def test_linked_list_optimized():
    ll = LinkedList()
    
    # Append and traverse
    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.traverse() == [1, 2, 3]
    
    # Prepend
    ll.prepend(0)
    assert ll.traverse() == [0, 1, 2, 3]

    # Find
    assert ll.find(2) is True
    assert ll.find(5) is False

    # Delete head, tail, and middle
    ll.delete(0)
    ll.delete(3)
    ll.delete(2)
    assert ll.traverse() == [1]
    
    # Delete non-existing
    assert ll.delete(10) is False
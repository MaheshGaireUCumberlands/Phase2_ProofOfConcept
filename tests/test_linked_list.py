import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.linked_list import LinkedList

def test_linked_list_insert_and_traverse():
    ll = LinkedList()
    ll.insert(10)
    ll.insert(20)
    assert ll.traverse() == [10, 20]
    ll.delete(10)
    assert ll.traverse() == [20]

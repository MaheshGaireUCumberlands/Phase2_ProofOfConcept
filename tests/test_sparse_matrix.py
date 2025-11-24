import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.sparse_matrix import SparseMatrix

def test_sparse_matrix_operations():
    sm = SparseMatrix(3, 3)

    # Test insertion and retrieval
    sm.set_value(0, 0, 10)
    sm.set_value(1, 2, 20)
    assert sm.get_value(0, 0) == 10
    assert sm.get_value(1, 2) == 20
    assert sm.get_value(2, 2) == 0  # default zero for unset

    # Test update value
    sm.set_value(0, 0, 30)
    assert sm.get_value(0, 0) == 30

    # Test out-of-bounds access
    with pytest.raises(IndexError):
        sm.set_value(5, 5, 100)
    with pytest.raises(IndexError):
        sm.get_value(5, 5)
import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.sparse_matrix import SparseMatrix

def test_sparse_matrix_insert_and_get():
    mat = SparseMatrix(rows=3, cols=3)
    mat.insert(0, 0, 10)
    mat.insert(1, 2, 5)
    assert mat.get(0, 0) == 10
    assert mat.get(1, 2) == 5
    assert mat.get(2, 2) == 0  # empty cell

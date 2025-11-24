import numpy as np

class SparseMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = {}  # Store non-zero values as {(row, col): value}

    def set_value(self, row, col, value):
        """Set a value at position (row, col)."""
        if row >= self.rows or col >= self.cols or row < 0 or col < 0:
            raise IndexError("Row or column out of bounds")
        if value != 0:
            self.data[(row, col)] = value
        elif (row, col) in self.data:
            del self.data[(row, col)]  # Remove zero values

    def get_value(self, row, col):
        """Get a value at position (row, col)."""
        if row >= self.rows or col >= self.cols or row < 0 or col < 0:
            raise IndexError("Row or column out of bounds")
        return self.data.get((row, col), 0)

    def __str__(self):
        """Print matrix in grid form."""
        result = []
        for r in range(self.rows):
            row_vals = []
            for c in range(self.cols):
                row_vals.append(str(self.get_value(r, c)))
            result.append(" ".join(row_vals))
        return "\n".join(result)

class SparseMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = {}  # key: (row, col), value: element

    def insert(self, row, col, value):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.data[(row, col)] = value
        else:
            raise IndexError("Index out of bounds")

    def get(self, row, col):
        return self.data.get((row, col), 0)

    def delete(self, row, col):
        if (row, col) in self.data:
            del self.data[(row, col)]

    def display(self):
        for r in range(self.rows):
            row_vals = [self.get(r, c) for c in range(self.cols)]
            print(row_vals)

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data_structures.sparse_matrix import SparseMatrix
from data_structures.adjacency_list import AdjacencyList
from data_structures.stack import Stack
from data_structures.queue import Queue
from data_structures.linked_list import LinkedList

def main():
    print("=== Sparse Matrix Demo ===")
    sm = SparseMatrix(3, 3)
    sm.insert(0, 0, 5)
    sm.insert(1, 2, 8)
    sm.display()

    print("\n=== Adjacency List Demo ===")
    adj = AdjacencyList()
    adj.add_edge("A", "B")
    adj.add_edge("A", "C")
    adj.display()

    print("\n=== Stack Demo ===")
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.display()
    print("Pop:", stack.pop())

    print("\n=== Queue Demo ===")
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.display()
    print("Dequeue:", queue.dequeue())

    print("\n=== Linked List Demo ===")
    ll = LinkedList()
    ll.insert_at_end(100)
    ll.insert_at_end(200)
    ll.traverse()
    ll.delete(100)
    ll.traverse()

if __name__ == "__main__":
    main()
import time
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import matplotlib.pyplot as plt
from data_structures.sparse_matrix import SparseMatrix
from data_structures.linked_list import LinkedList
from data_structures.stack import Stack
from data_structures.queue import Queue

# Sizes for stress testing
sizes = [1000, 5000, 10000, 20000]

# Store results
results = {
    'SparseMatrix_set': [],
    'SparseMatrix_get': [],
    'LinkedList_insert': [],
    'LinkedList_traverse': [],
    'Stack_push': [],
    'Stack_pop': [],
    'Queue_enqueue': [],
    'Queue_dequeue': []
}

# Test SparseMatrix
for n in sizes:
    sm = SparseMatrix(n, n)
    start = time.time()
    for i in range(n):
        sm.set_value(i, i, i)
    results['SparseMatrix_set'].append(time.time() - start)

    start = time.time()
    for i in range(n):
        sm.get_value(i, i)
    results['SparseMatrix_get'].append(time.time() - start)

# Test LinkedList
for n in sizes:
    ll = LinkedList()
    start = time.time()
    for i in range(n):
        ll.append(i)
    results['LinkedList_insert'].append(time.time() - start)

    start = time.time()
    ll.traverse()
    results['LinkedList_traverse'].append(time.time() - start)

# Test Stack
for n in sizes:
    stack = Stack()
    start = time.time()
    for i in range(n):
        stack.push(i)
    results['Stack_push'].append(time.time() - start)

    start = time.time()
    for i in range(n):
        stack.pop()
    results['Stack_pop'].append(time.time() - start)

# Test Queue
for n in sizes:
    queue = Queue()
    start = time.time()
    for i in range(n):
        queue.enqueue(i)
    results['Queue_enqueue'].append(time.time() - start)

    start = time.time()
    for i in range(n):
        queue.dequeue()
    results['Queue_dequeue'].append(time.time() - start)

# Plotting
plt.figure(figsize=(12, 8))
plt.plot(sizes, results['SparseMatrix_set'], marker='o', label='SparseMatrix Set')
plt.plot(sizes, results['SparseMatrix_get'], marker='o', label='SparseMatrix Get')
plt.plot(sizes, results['LinkedList_insert'], marker='o', label='LinkedList Insert')
plt.plot(sizes, results['LinkedList_traverse'], marker='o', label='LinkedList Traverse')
plt.plot(sizes, results['Stack_push'], marker='o', label='Stack Push')
plt.plot(sizes, results['Stack_pop'], marker='o', label='Stack Pop')
plt.plot(sizes, results['Queue_enqueue'], marker='o', label='Queue Enqueue')
plt.plot(sizes, results['Queue_dequeue'], marker='o', label='Queue Dequeue')
plt.xlabel('Input Size')
plt.ylabel('Time (seconds)')
plt.title('Phase 3: Optimized Data Structures Performance')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('plots/phase3_performance.png')
plt.show()

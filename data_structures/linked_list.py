class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None  # Optimize append by tracking tail

    def append(self, data):
        """Add a node to the end of the list in O(1) time."""
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def prepend(self, data):
        """Add a node to the beginning of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def delete(self, data):
        """Delete first occurrence of data."""
        current = self.head
        prev = None
        while current:
            if current.data == data:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                # Update tail if deleted node was tail
                if current == self.tail:
                    self.tail = prev
                return True
            prev = current
            current = current.next
        return False  # data not found

    def find(self, data):
        """Return True if data is in list."""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def traverse(self):
        """Return all elements as a list."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def is_empty(self):
        return self.head is None

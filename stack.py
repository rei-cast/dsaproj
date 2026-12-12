class Stack:
    def __init__(self, capacity=10):
        self.items = []
        self.capacity = capacity

    def push(self, element):
        if self.is_full():
            return False
        self.items.append(element)
        return True

    def pop(self, element):
        if self.is_empty():
            return None
        return self.items.pop()

    def remove(self, element):
        if self.is_empty():
            return None
        return self.items.remove()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) >= self.capacity

    def size(self):
        return len(self.items)

    def display(self):
        return list(self.items)
class Node:
    def __init__(self, plate, space=None, number=0):
        self.plate, self.space, self.number = plate, space, number
        self.prev = self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, node):  # insert last
        node.prev, node.next = self.tail, None
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node

    def find(self, plate):  # search by key tas one node at a time
        node = self.head
        while node and node.plate != plate:
            node = node.next
        return node

    def remove(self, node):  # relink the two nodes next to e/o
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None

    def forward(self):
        node = self.head
        while node:
            yield node
            node = node.next

    def backward(self):
        node = self.tail
        while node:
            yield node
            node = node.prev

    def sort(self, key):  # recursive merge sort | only the links change
        self.head = merge_sort(self.head, key)
        prev, node = None, self.head
        while node:  # rebuild prev links and tail
            node.prev = prev
            prev, node = node, node.next
        self.tail = prev


def merge_sort(head, key):
    if head is None or head.next is None:  # base case
        return head
    slow, fast = head, head.next
    while fast and fast.next:  # find the middle
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None
    a, b = merge_sort(head, key), merge_sort(second, key)
    start = end = Node("")
    while a and b:
        if key(a) <= key(b):
            end.next, a = a, a.next
        else:
            end.next, b = b, b.next
        end = end.next
    end.next = a or b
    return start.next
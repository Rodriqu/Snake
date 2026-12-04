from Node import Node
from copy import copy

class Snake:
    def __init__(self, head=None, tail=None, direction='N'):
        self.tail = Node()
        self.head = Node()
        self.tail.data = tail
        self.head.data = head
        self.direction = direction

    def insert(self, data):
        if self.tail.data:
            new_node = Node(data, self.tail)
            self.tail = new_node
        else:
            self.tail.data = data

    def size(self):
        current = self.tail
        count = 0
        while current:
            count += 1
            current = current.get_next()
        return count + 1

    def insert_on_end(self, data):
        current = self.tail
        while current.get_next():
            current = current.get_next()
        current.set_next(Node(copy(data)))


    def insert_on_head(self):
        self.insert_on_end(self.head.get_data())

    def place_tail_on_head(self):
        self.insert_on_head()
        self.tail = self.tail.get_next()

    

    

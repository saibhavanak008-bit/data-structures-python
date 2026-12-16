from ds.linked_list import singly_linked_list

class Stack:
    def __init__(self):
        self._data = []

    def push(self,val):
        self._data.append(val)

    def pop(self):
        if not self._data:
            raise IndexError
        else:
            return self._data.pop()

    def peek(self):
        if not self._data:
            raise IndexError
        else:
            return self._data[-1]

    def is_empty(self):
        return True if not self._data else False

    def __len__(self):
        return len(self._data)

class Queue:
    def __init__(self):
        self._list = singly_linked_list()

    def enqueue(self,val):
        self._list.append(val)

    def dequeue(self):
        return self._list.pop_left()

    def peek(self):
        if not self._list.head:
            raise IndexError("Peek from empty queue..")
        else:
            return self._list.head.val

    def is_empty(self):
        return len(self._list)==0
    
    def __len__(self):
        return len(self._list)
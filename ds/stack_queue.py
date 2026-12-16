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

    
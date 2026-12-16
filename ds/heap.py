class MinHeap:
    def __init__(self,items = None):
        self._data = list(items) if items else []
        for i in range(len(self._data)//2-1,-1,-1):
            self._sift_down(i)

    def _before(self,a,b):
        return a<b

    def push(self,val):
        self._data.append(val)
        self._sift_up(len(self._data)-1)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty heap..")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)

        return top

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty heap..")
        return self._data[0]

    def is_empty(self):
        return len(self._data)==0

    def _sift_up(self,i):
        while i>0:
            parent = (i-1)//2
            if self._before(self._data[i],self._data[parent]):
                self._data[i],self._data[parent] = self._data[parent],self._data[i]
                i = parent
            else:
                break

    def _sift_down(self,i):
        n = len(self._data)
        while True:
            parent = i
            left = 2*i+1
            right = 2*i+2

            if left<n and self._before(self._data[left],self._data[parent]):
                parent = left
            if right<n and self._before(self._data[right],self._data[parent]):
                parent = right
            if parent == i:
                break
            self._data[i],self._data[parent] = self._data[parent],self._data[i]
            i = parent

    def __len__(self):
        return len(self._data)

class MaxHeap(MinHeap):
    def _before(self,a,b):
        return a>b
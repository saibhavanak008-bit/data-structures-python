class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class singly_linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self,val):
        node = Node(val)
        if not self.head:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self._size += 1

    def prepend(self,val):
        node = Node(val)
        if not self.head:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node
        self._size += 1

    def find(self,val):
        curr = self.head
        index = 0
        while curr:
            if curr.val == val:
                return index
            else:
                curr = curr.next
                index += 1
        return -1           #Not Found...

    def insert_at(self,idx,val):
        curr = self.head
        count = 0
        node = Node(val)
        if idx<0 or idx>self._size:
            raise IndexError
        elif idx == 0:
            self.prepend(val)
        elif idx == self._size:
            self.append(val)
        else:
            while count < idx-1:
                curr = curr.next
                count += 1
            temp = curr.next
            curr.next = node
            node.next = temp
            self._size += 1

    def delete(self,val):
        if not self.head:
            return False
        if self.head.val == val:
            self.head = self.head.next
            self._size -= 1
            if not self.head:
                self.tail = None
            return True
        prev = self.head
        curr = self.head.next
        while curr:
            if curr.val == val:
                prev.next = curr.next
                if curr is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next

        return False

    def reverse(self):
        prev = None
        curr = self.head
        self.tail = self.head
        if not curr or not curr.next:
            return self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev
        return self.head

    def __str__(self):
        return " -> ".join(str(v) for v in self) + " -> None"
    
    def __iter__(self):
        curr = self.head
        while curr:
            yield curr.val
            curr = curr.next

    def __len__(self):
        return self._size
    
    def pop_left(self):
        if not self.head:
            raise IndexError
        else:
            new_node = self.head.val
            self.head = self.head.next
            if not self.head:
                self.tail = self.head
            self._size -= 1
            return new_node
    
l = singly_linked_list()      # or SinglyLinkedList() after renaming
for x in [1, 2, 3]:
    l.append(x)
l.delete(1)
print(list(l), len(l), l.head.val, l.tail.val)

class DNode:
    def __init__(self,val):
        self.val = val 
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self,val):
        node = DNode(val)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self._size += 1
        return node

    def prepend(self,val):
        node = DNode(val)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self._size += 1
        return node

    def remove_node(self,node):
        if node.prev :
            node.prev.next = node.next 
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None
        self._size -= 1

    def pop_left(self):
        if self.head is None:
            raise IndexError("pop from an empty list..")
        val = self.head.val
        self.remove_node(self.head)
        return val

    def pop(self):
        if self.tail is None:
            raise IndexError("pop from an empty list")
        val = self.tail.val
        self.remove_node(self.tail)
        return val

    def to_list_backward(self):
        out = []
        curr = self.tail
        while curr:
            out.append(curr.val)
            curr = curr.prev
        return out

    def find(self, val):                    # O(n)
        curr = self.head
        index = 0
        while curr:
            if curr.val == val:
                return index
            curr = curr.next
            index += 1
        return -1

    def delete(self, val):                  # O(n) to find, O(1) to remove
        curr = self.head
        while curr:
            if curr.val == val:
                self.remove_node(curr)
                return True
            curr = curr.next
        return False

    def __len__(self):
        return self._size

    def __iter__(self):
        curr = self.head
        while curr:
            yield curr.val
            curr = curr.next

    def __str__(self):
        return " <-> ".join(map(str, self))
    
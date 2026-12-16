from collections import deque

class TreeNode:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
        self._size = 0

    def insert(self,key):
        node = TreeNode(key)
        if self.root is None:
            self.root = node
            self._size += 1
            return 
        curr = self.root
        while True:
            if key == curr.key:
                return  False #ignore duplicates
            if key < curr.key :
                if curr.left is None:
                    curr.left = node
                    break
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = node
                    break
                curr = curr.right
        self._size += 1
        return True

    def search(self,key):
        curr = self.root
        while curr:
            if key == curr.key:
                return True
            curr = curr.left if key<curr.key else curr.right

        return False

    def min(self):
        if self.root is None:
            raise ValueError("tree is empty..")
        curr = self.root
        while curr.left:
            curr = curr.left
        return curr.key

    def max(self):
        if self.root is None:
            raise ValueError("tree is empty..")
        curr = self.root
        while curr.right:
            curr = curr.right
        return curr.key

    def height(self):
        def _height(node):
            if node is None:
                return -1
            return 1+max(_height(node.left),_height(node.right))
        return _height(self.root)

    def inorder(self):
        res = []
        def _go(node):
            if node:
                _go(node.left)
                res.append(node.key)
                _go(node.right)
        _go(self.root)
        return res

    def preorder(self):
        res = []
        def _go(node):
            if node:
                res.append(node.key)
                _go(node.left)
                _go(node.right)
        _go(self.root)
        return res

    def postorder(self):
        res = []
        def _go(node):
            if node:
                _go(node.left)
                _go(node.right)
                res.append(node.key)
        _go(self.root)
        return res

    def level_order(self):
        res = []
        if self.root is None:
            return res
        q = deque([self.root])
        while q:
            node = q.popleft()
            res.append(node.key)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        return res

    def delete(self,key):
        if not self.search(key):
            return False
        self.root = self._delete(self.root,key)
        self._size -= 1
        return True

    def _delete(self,node,key):
        if node is None:
            return None
        if key<node.key:
            node.left = self._delete(node.left,key)
        elif key>node.key:
            node.right = self._delete(node.right,key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.key = succ.key
            node.right = self._delete(node.right,succ.key)
        return node

    def __len__(self):
        return self._size
    
    def __contains__(self, key):
        return self.search(key)
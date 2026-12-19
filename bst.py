from collections import deque


class Node:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None
        self.parent = None


class BST:
    def __init__(self):
        self.root = None
        self.last_search_path = []

    def insert(self, key, data):
        if self.search(key)[0] is not None:
            return False
        node = Node(key, data)
        if self.root is None:
            self.root = node
            return True

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = node
                    node.parent = current
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    node.parent = current
                    return True
                current = current.right

    def search(self, key):
        path = []
        current = self.root
        while current is not None:
            path.append(current.key)
            if key == current.key:
                self.last_search_path = path
                return current, path
            current = current.left if key < current.key else current.right
        self.last_search_path = path
        return None, path

    def delete(self, key):
        node, _ = self.search(key)
        if node is None:
            return False

        if node.left is not None and node.right is not None:
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.data = successor.data
            return self._delete_node(successor)

        return self._delete_node(node)

    def _delete_node(self, node):
        child = node.left if node.left is not None else node.right
        if node.parent is None:
            self.root = child
            if child is not None:
                child.parent = None
        elif node.parent.left is node:
            node.parent.left = child
            if child is not None:
                child.parent = node.parent
        else:
            node.parent.right = child
            if child is not None:
                child.parent = node.parent
        node.left = None
        node.right = None
        node.parent = None
        return True

    def preorder(self):
        result = []

        def visit(node):
            if node is not None:
                result.append(node.key)
                visit(node.left)
                visit(node.right)

        visit(self.root)
        return result

    def inorder(self):
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result

    def postorder(self):
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                visit(node.right)
                result.append(node.key)

        visit(self.root)
        return result

    def levelorder(self):
        if self.root is None:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return result

    def minimum(self):
        if self.root is None:
            return None
        node = self.root
        while node.left is not None:
            node = node.left
        return node.key

    def maximum(self):
        if self.root is None:
            return None
        node = self.root
        while node.right is not None:
            node = node.right
        return node.key

    def height(self, node=None, from_root=True):
        if from_root:
            node = self.root
        if node is None:
            return -1
        return 1 + max(self.height(node.left, False), self.height(node.right, False))

    def balance_factor(self):
        if self.root is None:
            return 0
        return self.height(self.root.left, False) - self.height(self.root.right, False)

    def size(self):
        return len(self.inorder())


class AVLNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, key, data):
        self.root = self._insert(self.root, key, data)

    def _insert(self, node, key, data):
        if node is None:
            return AVLNode(key, data)
        if key == node.key:
            return node
        if key < node.key:
            node.left = self._insert(node.left, key, data)
        else:
            node.right = self._insert(node.right, key, data)
        return self._rebalance(node)

    def _height(self, node):
        return node.height if node is not None else 0

    def _balance(self, node):
        return self._height(node.left) - self._height(node.right) if node is not None else 0

    def _rebalance(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))
        balance = self._balance(node)
        if balance > 1 and self._balance(node.left) >= 0:
            return self._rotate_right(node)
        if balance < -1 and self._balance(node.right) <= 0:
            return self._rotate_left(node)
        if balance > 1:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if balance < -1:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def _rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        node.height = 1 + max(self._height(node.left), self._height(node.right))
        new_root.height = 1 + max(self._height(new_root.left), self._height(new_root.right))
        return new_root

    def _rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        node.height = 1 + max(self._height(node.left), self._height(node.right))
        new_root.height = 1 + max(self._height(new_root.left), self._height(new_root.right))
        return new_root

    def inorder(self):
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result

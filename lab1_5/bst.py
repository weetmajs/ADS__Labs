from collections import deque


class Node:
    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, s):
        if self.root is None:
            self.root = Node(s)
            return
        cur = self.root
        while True:
            if s.name < cur.v.name:
                if cur.l is None:
                    cur.l = Node(s)
                    return
                cur = cur.l
            elif s.name > cur.v.name:
                if cur.r is None:
                    cur.r = Node(s)
                    return
                cur = cur.r
            else:
                return

    def find(self, name):
        cur = self.root
        while cur:
            if name < cur.v.name:
                cur = cur.l
            elif name > cur.v.name:
                cur = cur.r
            else:
                return cur.v
        return None

    def bfs(self):
        res = []
        if not self.root:
            return res
        q = deque([self.root])
        while q:
            n = q.popleft()
            res.append(n.v)
            if n.l:
                q.append(n.l)
            if n.r:
                q.append(n.r)
        return res

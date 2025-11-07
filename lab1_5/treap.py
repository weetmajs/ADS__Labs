import random
from collections import deque


class TNode:
    def __init__(self, v):
        self.v = v
        self.key = v.name
        self.p = random.randint(1, 10**9)
        self.l = None
        self.r = None


def split(t, key):
    if t is None:
        return None, None
    if key < t.key:
        a, b = split(t.l, key)
        t.l = b
        return a, t
    else:
        a, b = split(t.r, key)
        t.r = a
        return t, b


def merge(a, b):
    if a is None or b is None:
        return a or b
    if a.p > b.p:
        a.r = merge(a.r, b)
        return a
    else:
        b.l = merge(a, b.l)
        return b


class Treap:
    def __init__(self):
        self.root = None

    def insert(self, s):
        n = TNode(s)
        self.root = self._insert(self.root, n)

    def _insert(self, t, n):
        if t is None:
            return n
        if n.p > t.p:
            a, b = split(t, n.key)
            n.l, n.r = a, b
            return n
        if n.key < t.key:
            t.l = self._insert(t.l, n)
        elif n.key > t.key:
            t.r = self._insert(t.r, n)
        return t

    def find(self, name):
        t = self.root
        while t:
            if name < t.key:
                t = t.l
            elif name > t.key:
                t = t.r
            else:
                return t.v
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

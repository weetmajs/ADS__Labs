class Node:
    def __init__(self, v):
        self.v = v
        self.prev = None
        self.next = None


class DoublyList:
    def __init__(self):
        self.head = None

    def append(self, v):
        n = Node(v)
        if self.head is None:
            self.head = n
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n
        n.prev = cur

    def to_list(self):
        out = []
        cur = self.head
        while cur:
            out.append(cur.v)
            cur = cur.next
        return out

    def insertion_sort(self):
        cur = self.head.next
        while cur:
            x = cur.v
            p = cur.prev
            while p and p.v.rate() > x.rate():
                p.next.v = p.v
                p = p.prev
            if p:
                p.next.v = x
            else:
                self.head.v = x
            cur = cur.next

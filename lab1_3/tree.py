from typing import Optional, Callable, List
from student import Student


class Node:
    def __init__(self, value: Student):
        self.value = value
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None


class BinarySearchTree:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, s: Student) -> bool:
        if self.root is None:
            self.root = Node(s)
            return True
        cur = self.root
        while True:
            if s.student_id == cur.value.student_id:
                return False
            if s.student_id < cur.value.student_id:
                if cur.left is None:
                    cur.left = Node(s)
                    return True
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(s)
                    return True
                cur = cur.right

    def preorder(self) -> List[Student]:
        out: List[Student] = []
        def dfs(n: Optional[Node]):
            if n is None:
                return
            out.append(n.value)
            dfs(n.left)
            dfs(n.right)
        dfs(self.root)
        return out

    def find_all(self, predicate: Callable[[Student], bool]) -> List[Student]:
        res: List[Student] = []
        def dfs(n: Optional[Node]):
            if n is None:
                return
            if predicate(n.value):
                res.append(n.value)
            dfs(n.left)
            dfs(n.right)
        dfs(self.root)
        return res

    def delete(self, student_id: int) -> None:
        def min_node(n: Node) -> Node:
            while n.left is not None:
                n = n.left
            return n
        def remove(n: Optional[Node], key: int) -> Optional[Node]:
            if n is None:
                return None
            if key < n.value.student_id:
                n.left = remove(n.left, key)
            elif key > n.value.student_id:
                n.right = remove(n.right, key)
            else:
                if n.left is None:
                    return n.right
                if n.right is None:
                    return n.left
                succ = min_node(n.right)
                n.value = succ.value
                n.right = remove(n.right, succ.value.student_id)
            return n
        self.root = remove(self.root, student_id)

    def delete_by_predicate(self, predicate: Callable[[Student], bool]) -> int:
        matches = self.find_all(predicate)
        for s in matches:
            self.delete(s.student_id)
        return len(matches)

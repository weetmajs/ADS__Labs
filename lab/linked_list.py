from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Generator, Optional


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None

    def is_empty(self) -> bool:
        return self.head is None

    def push_front(self, value: int) -> None:
        self.head = Node(value, self.head)

    def push_back(self, value: int) -> None:
        if self.head is None:
            self.head = Node(value)
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = Node(value)

    def remove_first(self, value: int) -> bool:
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.value == value:
                prev.next = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    def remove_if(self, predicate: Callable[[int], bool]) -> int:
        count = 0
        dummy = Node(0, self.head)
        prev = dummy
        cur = self.head
        while cur is not None:
            if predicate(cur.value):
                prev.next = cur.next
                count += 1
            else:
                prev = cur
            cur = cur.next
        self.head = dummy.next
        return count

    def __iter__(self) -> Generator[int, None, None]:
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __repr__(self) -> str:
        return "SinglyLinkedList([" + ", ".join(str(x) for x in self) + "])"

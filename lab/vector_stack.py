from typing import List, Optional


def is_valid_octal_string(s: str) -> bool:
    if not isinstance(s, str) or len(s) == 0:
        return False
    for ch in s:
        if ch < '0' or ch > '7':
            return False
    return True


class OctalStackVector:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._arr: List[Optional[str]] = [None] * capacity
        self._n: int = 0

    def is_full(self) -> bool:
        return self._n == len(self._arr)

    def is_empty(self) -> bool:
        return self._n == 0

    def push(self, value: str) -> bool:
        if self.is_full():
            return False
        if not is_valid_octal_string(value):
            return False
        self._arr[self._n] = value
        self._n += 1
        return True

    def pop(self) -> str:
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        self._n -= 1
        v = self._arr[self._n]
        self._arr[self._n] = None
        assert isinstance(v, str)
        return v

    def __repr__(self) -> str:
        body = ", ".join(self._arr[i] for i in range(self._n) if self._arr[i] is not None)
        return f"OctalStackVector([{body}])"


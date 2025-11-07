from linked_list import SinglyLinkedList
from vector_stack import OctalStackVector


def int_to_octal_str(n: int) -> str:
    return format(n, "o")


def demo_level1():
    stack = OctalStackVector(capacity=10)
    for s in ["7", "10", "55", "123", "0", "377"]:
        stack.push(s)
    print("Level 1:", stack)
    print("pop ->", stack.pop())
    print("pop ->", stack.pop())
    print("After pops:", stack)


def demo_level2():
    lst = SinglyLinkedList()
    for x in [5, -2, 13, 0, -7, 8]:
        lst.push_back(x)
    lst.remove_first(13)
    lst.remove_first(0)
    print("Level 2:", lst)
    return lst


def demo_level3():
    lst = SinglyLinkedList()
    for x in [12, -3, 7, -15, 64, -1, 0]:
        lst.push_back(x)

    negatives = []
    for v in list(lst):
        if v < 0:
            negatives.append(v)

    lst.remove_if(lambda v: v < 0)

    stack = OctalStackVector(capacity=max(10, len(negatives)))
    for v in negatives:
        inv = abs(v)
        oct_s = int_to_octal_str(inv)
        stack.push(oct_s)

    print("Level 3:", "List:", lst, "Stack:", stack)


if __name__ == "__main__":
    demo_level1()
    demo_level2()
    demo_level3()

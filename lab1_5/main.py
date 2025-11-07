from student import Student
from level1 import remove_male_course6_dorm
from bst import BST
from treap import Treap


def header():
    print(f"{'Surname':<10} | {'Name':<10} | {'Crs':^5} | {'Sex':^6} | {'Dorm':^3}")
    print("-" * 46)


data = [
    Student("Ivanov", "Petro", 6, "M", True),
    Student("Shevch", "Olena", 3, "F", False),
    Student("Koval", "Maksym", 1, "M", False),
    Student("Melnyk", "Sofia", 2, "F", True),
    Student("Bondar", "Iryna", 4, "F", False),
    Student("Hryts", "Nazar", 6, "M", True),
    Student("Savchuk", "Andrii", 5, "M", True),
    Student("Danyl", "Oksana", 2, "F", False),
    Student("Tkachen", "Ivan", 6, "M", False),
    Student("Petren", "Daria", 6, "F", True),
    Student("Pilip", "Taras", 6, "M", True),
    Student("Kryvon", "Yana", 3, "F", False),
    Student("Zhuk", "Sergiy", 2, "M", True),
    Student("Bila", "Tamara", 1, "F", False),
    Student("Moroz", "Bohdan", 4, "M", False),
    Student("Sydor", "Katya", 5, "F", True),
    Student("Cherny", "Lena", 3, "F", False),
    Student("Lysen", "Roman", 2, "M", False),
    Student("Halush", "Stepan", 6, "M", True),
    Student("Horob", "Ihor", 2, "M", False),
]

print("Level 1: ARRAY, sequential search remove M, course=6, dorm=yes")
header()
for s in data:
    print(s.to_row())
data_after = remove_male_course6_dorm(data)
print("\nAfter removal:")
header()
for s in data_after:
    print(s.to_row())

print("\nLevel 2: BST by name, BFS and find")
bst = BST()
for s in data_after:
    bst.insert(s)
header()
for s in bst.bfs():
    print(s.to_row())
targets = ["Petro", "Sofia", "Noname"]
for t in targets:
    f = bst.find(t)
    print(("Found: " + f.to_row()) if f else ("Not found: " + t))

print("\nLevel 3: Treap by name (amortized), BFS and find")
tr = Treap()
for s in data_after:
    tr.insert(s)
header()
for s in tr.bfs():
    print(s.to_row())
for t in targets:
    f = tr.find(t)
    print(("Found: " + f.to_row()) if f else ("Not found: " + t))

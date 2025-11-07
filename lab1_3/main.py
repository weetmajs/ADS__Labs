from datetime import date
from student import Student
from tree import BinarySearchTree


def header():
    print(f"{'StudID':>8} | {'Surname':<12} | {'Name':<12} | {'Crs':^5} | {'Birthdate'}")
    print("-" * 58)


def winter_course2(s: Student) -> bool:
    return s.course == 2 and s.born_in_winter()


data = [
    Student("Ivanov", "Petro", 2, 102003, date(2005, 12, 15)),
    Student("Shevch", "Olena", 3, 101002, date(2004, 7, 3)),
    Student("Bondar", "Iryna", 2, 104001, date(2006, 1, 21)),
    Student("Koval", "Maksym", 1, 100500, date(2007, 5, 2)),
    Student("Melnyk", "Sofia", 2, 103007, date(2006, 2, 9)),
    Student("Savchuk", "Andrii", 4, 107777, date(2003, 10, 30)),
    Student("Danyl", "Oksana", 5, 120010, date(2002, 3, 14)),
    Student("Hryts", "Nazar", 2, 111111, date(2006, 6, 1)),
]

t = BinarySearchTree()
for s in data:
    t.insert(s)

print("Before:")
header()
for s in t.preorder():
    print(s.to_row())

found = t.find_all(winter_course2)
print("\nFound (course=2, winter-born):" if found else "\nFound: none")
if found:
    header()
    for s in found:
        print(s.to_row())

removed = t.delete_by_predicate(winter_course2)
print(f"\nRemoved: {removed}")

print("\nAfter:")
header()
for s in t.preorder():
    print(s.to_row())

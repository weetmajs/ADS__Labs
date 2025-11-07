from student import Student
from level1 import insertion_sort
from level2 import DoublyList
from level3 import bucket_sort


data = [
    Student("Ivanov", 30, 4),
    Student("Shevch", 28, 10),
    Student("Koval", 32, 0),
    Student("Melnyk", 30, 2),
    Student("Bondar", 25, 9),
    Student("Hryts", 29, 3),
    Student("Savchuk", 31, 7),
]


def header():
    print(f"{'Surname':<10} | {'All':^5} | {'Missed':^6} | Rate")
    print("-" * 35)


print("Level 1: ARRAY + insertion sort")
a = data.copy()
header()
for s in a:
    print(s.to_row())
insertion_sort(a)
print("\nSorted:")
header()
for s in a:
    print(s.to_row())


print("\nLevel 2: DOUBLY LINKED LIST + insertion sort")
dl = DoublyList()
for s in data:
    dl.append(s)
header()
for s in dl.to_list():
    print(s.to_row())
dl.insertion_sort()
print("\nSorted:")
header()
for s in dl.to_list():
    print(s.to_row())


print("\nLevel 3: ARRAY + bucket sort")
b = data.copy()
header()
for s in b:
    print(s.to_row())
b = bucket_sort(b)
print("\nSorted:")
header()
for s in b:
    print(s.to_row())

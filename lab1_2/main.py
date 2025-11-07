from triangle import Triangle
from hash_table import HashTable


size = int(input("Hash table size: "))
n = int(input("Number of triangles: "))

table = HashTable(size)

ins = 0
for _ in range(n):
    t = Triangle()
    if table.insert(t):
        ins += 1

print("Before:")
print(table)
print("Inserted:", ins, "of", n)

thr = float(input("Delete perimeter > "))
table.delete_by_perimeter_greater(thr)

print("After:")
print(table)

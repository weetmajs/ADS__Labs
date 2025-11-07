import math

def arrangements_no_repetition(n, k):
    if k > n or n < 0 or k < 0:
        return 0
    return math.factorial(n) // math.factorial(n - k)

def run_level1():
    print("=== LEVEL 1: ARRANGEMENTS WITHOUT REPETITION ===")
    n = int(input("Enter n (total elements, e.g. number of students): ").strip())
    k = int(input("Enter k (positions, e.g. 3): ").strip())
    val = arrangements_no_repetition(n, k)
    print(f"A({n},{k}) = {val}")

import itertools

def run_level2():
    print("\n=== LEVEL 2: MULTISET PERMUTATIONS (8-digit octal numbers) ===")
    digits = ['1']*3 + ['3']*1 + ['5']*1 + ['7']*3
    perms = set(itertools.permutations(digits, 8))
    numbers = [''.join(p) for p in perms]
    numbers.sort()
    count = len(numbers)
    print(f"Total distinct 8-digit numbers: {count}")
    out = input("Write the full list to file? (y/n) [default n]: ").strip().lower()
    if out == 'y':
        fname = "lab2_3/level2_numbers.txt"
        with open(fname, "w") as f:
            for num in numbers:
                f.write(num + "\n")
        print(f"Wrote {count} numbers to {fname}")

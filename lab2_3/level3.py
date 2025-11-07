import itertools

def run_level3():
    print("\n=== LEVEL 3: WRITE ALL ARRANGEMENTS (LEXICOGRAPHIC) ===")
    raw = input("Enter student names separated by comma (e.g. Ivan,Petro,Olena): ").strip()
    names = [s.strip() for s in raw.split(",") if s.strip()]
    if not names:
        print("No names entered.")
        return
    k = int(input("Enter k (arrangement length, e.g. 3): ").strip())
    names_sorted = sorted(names)
    perms = itertools.permutations(names_sorted, k)
    fname = "lab2_3/level3_output.txt"
    with open(fname, "w") as f:
        for p in perms:
            line = ", ".join(p)
            f.write(line + "\n")
    print(f"Wrote arrangements (lexicographic by sorted input) to {fname}")

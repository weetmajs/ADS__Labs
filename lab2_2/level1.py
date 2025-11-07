import re

pattern = re.compile(r'^[A-Z]+_?[A-Z0-9]+$')

def run_level1():
    print("=== LEVEL 1 ===")
    with open("lab2_2/words1.txt", "r") as f:
        for word in f.read().splitlines():
            if pattern.match(word):
                print(word)

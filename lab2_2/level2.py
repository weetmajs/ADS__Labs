def is_valid(word: str) -> bool:
    state = 0
    for ch in word:
        if state == 0:
            if ch.islower():
                state = 1
            else:
                return False
        elif state == 1:
            if ch.islower():
                state = 1
            elif ch == "_":
                state = 2
            elif ch.isupper() or ch.isdigit():
                state = 3
            else:
                return False
        elif state == 2:
            if ch.isupper() or ch.isdigit():
                state = 3
            else:
                return False
        elif state == 3:
            if ch.isupper() or ch.isdigit():
                state = 3
            else:
                return False
    return state == 1 or state == 3

def run_level2():
    print("\n=== LEVEL 2 ===")
    test_words = ["abc_ABC", "test99", "NOPE", "cat_"]
    for w in test_words:
        print(w, "->", "OK" if is_valid(w) else "FAIL")

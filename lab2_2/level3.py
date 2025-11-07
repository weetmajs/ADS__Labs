trans = {
    0: {"low": 1},
    1: {"low": 1, "_": 2, "up": 3, "dig": 3},
    2: {"up": 3, "dig": 3},
    3: {"up": 3, "dig": 3}
}

def char_type(ch: str) -> str:
    if ch.islower():
        return "low"
    if ch.isupper():
        return "up"
    if ch.isdigit():
        return "dig"
    return ch

def dfa(word: str) -> bool:
    state = 0
    for ch in word:
        t = char_type(ch)
        if t not in trans[state]:
            return False
        state = trans[state][t]
    return state in (1, 3)

def run_level3():
    print("\n=== LEVEL 3 ===")
    with open("lab2_2/words2.txt", "r") as f:
        parts = f.read().replace("@", "$").split("$")
        for w in parts:
            print(w, "->", "OK" if dfa(w) else "FAIL")

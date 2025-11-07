import random
import time
import csv
import matplotlib.pyplot as plt
from shell_sort import shell_sort_knuth
from insertion_sort import insertion_sort


def gen_random(n, maxv=10000):
    rnd = random.Random(123456)
    return [rnd.randint(0, maxv) for _ in range(n)]


def time_sort(sort_fn, data, repeats=3):
    vals = []
    for _ in range(repeats):
        a = data[:]
        t0 = time.perf_counter()
        sort_fn(a)
        t1 = time.perf_counter()
        vals.append(t1 - t0)
    return sum(vals) / len(vals)


def sizes_curve(sort_fn, name, sizes, repeats, csv_name, png_name):
    rows = []
    for n in sizes:
        data = gen_random(n)
        t = time_sort(sort_fn, data, repeats=repeats)
        rows.append((n, t))
    with open(csv_name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "time_sec"])
        w.writerows(rows)
    xs = [r[0] for r in rows]
    ys = [r[1] for r in rows]
    plt.figure()
    plt.title(name + " — time vs size")
    plt.plot(xs, ys, marker="o")
    plt.xlabel("n")
    plt.ylabel("seconds")
    plt.grid(True)
    plt.savefig(png_name, dpi=140, bbox_inches="tight")


def order_sets(n):
    best = list(range(n))
    worst = list(range(n - 1, -1, -1))
    rnd = gen_random(n, maxv=10**7)
    return best, rnd, worst


def order_benchmark(sort_fn, name, n, repeats_best=1, repeats_avg=1, repeats_worst=1, csv_name="", png_name=""):
    best, avg, worst = order_sets(n)
    tb = time_sort(sort_fn, best[:], repeats=repeats_best)
    ta = time_sort(sort_fn, avg[:], repeats=repeats_avg)
    tw = time_sort(sort_fn, worst[:], repeats=repeats_worst)
    rows = [("best", tb), ("avg", ta), ("worst", tw)]
    if csv_name:
        with open(csv_name, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["order", "time_sec"])
            w.writerows(rows)
    if png_name:
        plt.figure()
        plt.title(name + " — order impact (n=10000)")
        plt.bar([r[0] for r in rows], [r[1] for r in rows])
        plt.ylabel("seconds")
        plt.savefig(png_name, dpi=140, bbox_inches="tight")
    return dict(rows)


def run_all():
    sizes_shell = [100, 200, 400, 800, 1600, 3200, 6400]
    sizes_insertion = [100, 200, 400, 800, 1600, 3200]
    sizes_curve(shell_sort_knuth, "Shell (Knuth)", sizes_shell, repeats=2, csv_name="lab1_6_sizes_shell.csv", png_name="lab1_6_sizes_shell.png")
    sizes_curve(insertion_sort, "Insertion", sizes_insertion, repeats=2, csv_name="lab1_6_sizes_insertion.csv", png_name="lab1_6_sizes_insertion.png")
    n = 10000
    res_shell = order_benchmark(shell_sort_knuth, "Shell (Knuth)", n, repeats_best=1, repeats_avg=1, repeats_worst=1, csv_name="lab1_6_order_shell.csv", png_name="lab1_6_order_shell.png")
    res_ins = order_benchmark(insertion_sort, "Insertion", n, repeats_best=1, repeats_avg=1, repeats_worst=1, csv_name="lab1_6_order_insertion.csv", png_name="lab1_6_order_insertion.png")
    print("Shell order times:", res_shell)
    print("Insertion order times:", res_ins)

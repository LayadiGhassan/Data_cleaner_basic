import time
import numpy as np
import random
import matplotlib.pyplot as plt
import tracemalloc

def gen(n, type):
     l = random.sample(range(1, n + 1), n)

     if type == "rand":
         return l
     elif type == "asc":
         return sorted(l)
     else:
        return sorted(l, reverse=True)


def sel_sort(k):
    c = 0
    sw = 0
    n = len(k)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            c += 1
            if k[min_idx] > k[j]:
                min_idx = j

        if min_idx != i:
            k[i], k[min_idx] = k[min_idx], k[i]
            sw += 1

    return k, c, sw


def bub_sort(k):
    n = len(k)
    c = 0
    sw = 0

    for i in range(n):
        for j in range(n - i - 1):
            c += 1

            if k[j] > k[j + 1]:
                k[j], k[j + 1] = k[j + 1], k[j]
                sw += 1

    return k, c, sw

def merge(left, right):
    r = []
    i = j = 0
    c = 0
    sw = 0

    while i < len(left) and j < len(right):
        c += 1

        if left[i] < right[j]:
            r.append(left[i])
            i += 1
        else:
            r.append(right[j])
            j += 1
            sw += 1

    r.extend(left[i:])
    r.extend(right[j:])

    return r, c, sw
    

def merge_sort(k):
    if len(k) <= 1:
        return k, 0, 0

    mid = len(k) // 2

    left, comp1, swap1 = merge_sort(k[:mid])
    right, comp2, swap2 = merge_sort(k[mid:])

    r, c, sw = merge(left, right)

    return r, comp1 + comp2 + c, swap1 + swap2 + sw


def quick_sort(k, pivot_choosing="rand"):
    comparisons = 0
    swaps = 0

    def partition(low, high):
        nonlocal comparisons, swaps

        if pivot_choosing == "rand":
            pivot_index = random.randint(low, high)
            if pivot_index != high:
                k[pivot_index], k[high] = k[high], k[pivot_index]
                swaps += 1

        pivot = k[high]
        i = low - 1

        for j in range(low, high):
            comparisons += 1

            if k[j] <= pivot:
                i += 1
                if i != j:
                    k[i], k[j] = k[j], k[i]
                    swaps += 1

        if i + 1 != high:
            k[i + 1], k[high] = k[high], k[i + 1]
            swaps += 1

        return i + 1

    def sort(low, high):
        if low < high:
            pi = partition(low, high)
            sort(low, pi - 1)
            sort(pi + 1, high)

    k = k[:]
    sort(0, len(k) - 1)

    return k, comparisons, swaps



def run_test(func):

    sizes = list(range(10))
    types = ["rand", "asc", "desc"]
    results = {}

    for size in sizes:
        result = {}
        for typ in types:
            data = gen(size, typ)
            tracemalloc.start()
            start = time.perf_counter()
            cou, comp, swp = func(data)
            end = time.perf_counter()
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            result[typ] = {
                "comp": comp,
                "swap": swp,
                "time": end - start,
                "memory": peak
            }
        results[size] = result
    return results


def plot_all_observations(**sorting_results):

    sizes = list(range(10))
    types = ["rand", "asc", "desc"]

    metrics = [
        ("time", "Execution Time", "Time (seconds)"),
        ("comp", "Comparisons", "Comparisons"),
        ("swap", "Swaps", "Swaps"),
        ("memory", "Memory Usage", "Memory (bytes)")
    ]

    fig, axes = plt.subplots(3, 4, figsize=(24, 15))

    markers = ['o', 's', 'v', '+', '*', 'D']

    for row, typ in enumerate(types):

        for col, (metric, title, ylabel) in enumerate(metrics):

            ax = axes[row, col]

            for i, (name, results) in enumerate(sorting_results.items()):

                ax.plot(
                    sizes,
                    [results[s][typ][metric] for s in sizes],
                    marker=markers[i % len(markers)],
                    label=name
                )

            ax.set_title(f"{typ} - {title}")
            ax.set_xlabel("Input Size")
            ax.set_ylabel(ylabel)
            ax.legend()
            ax.grid(True)

    fig.suptitle("Sorting Algorithms Comparison", fontsize=18)

    plt.tight_layout(rect=[0, 0, 1, 0.96])

    plt.savefig("All_Observations.png", dpi=300)
    plt.show()

merge_results = run_test(merge_sort)
quick_results = run_test(quick_sort)

plot_all_observations(Merge=merge_results, Quick=quick_results)

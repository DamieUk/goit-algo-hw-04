import random
import timeit


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    res = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res


def timsort(arr):
    return sorted(arr)


def make_random(n):
    return [random.randint(0, n) for _ in range(n)]


def make_sorted(n):
    return list(range(n))


def make_reversed(n):
    return list(range(n, 0, -1))


def make_nearly_sorted(n):
    a = list(range(n))
    swaps = max(1, n // 100)
    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        a[i], a[j] = a[j], a[i]
    return a


def measure(func, data, number, repeat):
    t = timeit.Timer(lambda: func(list(data)))
    results = t.repeat(repeat=repeat, number=number)
    return min(results) / number


def main():
    random.seed(42)

    algos = [
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
        ("Timsort", timsort),
    ]

    datasets = [
        ("Random", make_random),
        ("Sorted", make_sorted),
        ("Reversed", make_reversed),
        ("Nearly Sorted", make_nearly_sorted),
    ]

    sizes = [300, 1000, 3000]

    print(f"{'Dataset':<14} {'Algorithm':<16} {'Size':<6} Time (s)")
    print("-" * 47)

    for dname, dgen in datasets:
        for size in sizes:
            data = dgen(size)
            if size <= 1000:
                number = 10
                repeat = 5
            else:
                number = 5
                repeat = 5
            for aname, algo in algos:
                t = measure(algo, data, number=number, repeat=repeat)
                print(f"{dname:<14} {aname:<16} {size:<6} {t:.6f}")


if __name__ == "__main__":
    main()

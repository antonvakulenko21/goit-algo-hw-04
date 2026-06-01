import random
import timeit


def insertion_sort(array):
    """Sort array by insertion sort."""
    result = array.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(array):
    """Sort array by merge sort."""
    if len(array) <= 1:
        return array.copy()

    middle = len(array) // 2
    left = merge_sort(array[:middle])
    right = merge_sort(array[middle:])
    return merge(left, right)


def merge(left, right):
    """Merge two sorted arrays."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(array):
    """Use Python built-in Timsort."""
    return sorted(array)


def measure_time(function, data, repeats=5):
    """Measure average execution time."""
    total_time = timeit.timeit(lambda: function(data), number=repeats)
    return total_time / repeats


def run_comparison():
    sizes = [100, 1000, 5000]
    algorithms = {
        "Insertion sort": insertion_sort,
        "Merge sort": merge_sort,
        "Timsort": timsort,
    }

    print("| Size | Insertion sort | Merge sort | Timsort |")
    print("|---:|---:|---:|---:|")

    for size in sizes:
        data = [random.randint(1, 10000) for _ in range(size)]
        times = []
        for algorithm in algorithms.values():
            times.append(measure_time(algorithm, data))
        print(f"| {size} | {times[0]:.6f} | {times[1]:.6f} | {times[2]:.6f} |")


if __name__ == "__main__":
    run_comparison()

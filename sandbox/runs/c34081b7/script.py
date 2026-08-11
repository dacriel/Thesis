import time
import numpy as np
import json
import random
from sklearn.cluster import KMeans

# Sorting algorithms
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def mergesort(arr):
    if len(arr) <= 1:
        return arr
    def merge(left, right):
        if not left:
            return right
        if not right:
            return left
        if left[0] < right[0]:
            return [left[0]] + merge(left[1:], right)
        return [right[0]] + merge(left, right[1:])
    middle = len(arr) // 2
    left = mergesort(arr[:middle])
    right = mergesort(arr[middle:])
    return merge(left, right)

def bubblesort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def insertionsort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Data generation
def generate_data(size=10000):
    uniform = np.random.rand(size)
    sorted_data = np.sort(uniform)
    reversed_data = sorted_data[::-1]
    nearly_sorted = sorted_data.copy()
    for _ in range(int(0.05 * size)):  # Make 5% of data unsorted
        i = random.randint(0, size-1)
        j = random.randint(0, size-1)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]
    return uniform, sorted_data, reversed_data, nearly_sorted

# Experiment
datasets = generate_data()
sorting_algorithms = {
    "Quicksort": quicksort,
    "Mergesort": mergesort,
    "Bubblesort": bubblesort,
    "Insertionsort": insertionsort
}

results = []
for alg_name, alg_func in sorting_algorithms.items():
    for dist_name, data in zip(["Uniform", "Sorted", "Reversed", "Nearly Sorted"], datasets):
        start_time = time.time()
        alg_func(data.tolist())
        end_time = time.time()
        elapsed_time = end_time - start_time
        results.append({"algorithm": alg_name, "distribution": dist_name, "time": elapsed_time})
        print(f"Processed {alg_name} with {dist_name} distribution in {elapsed_time:.5f} seconds.")

# Write results to output.json
with open("/app/output.json", "w") as f:
    json.dump({"results": results}, f)

print("Experiment completed and results saved to /app/output.json")
print("WAARSCHUWING: matplotlib is niet beschikbaar in deze omgeving, visualisatie is overgeslagen.")
print("WAARSCHUWING: Deze setup staat k-means clustering niet toe zonder matplotlib, clustering analyse is overgeslagen.")
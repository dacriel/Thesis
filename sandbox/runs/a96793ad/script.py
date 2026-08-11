import numpy as np
import time
import json
import matplotlib.pyplot as plt
from contextlib import contextmanager

# Step 1: Define sorting algorithms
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
    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    left_index, right_index = 0, 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1
    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result

def heapsort(arr):
    def heapify(arr, n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n and arr[l] > arr[largest]:
            largest = l
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(arr, n, largest)
    
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Utility to measure execution time
@contextmanager
def timer():
    start = time.time()
    yield lambda: time.time() - start

# Step 2: Generate datasets
def generate_data(distribution, size=10000):
    if distribution == 'random':
        return np.random.randint(0, size, size).tolist()
    elif distribution == 'partially_sorted':
        arr = np.arange(size)
        np.random.shuffle(arr[:size//2])
        return arr.tolist()
    elif distribution == 'reverse_sorted':
        return np.arange(size, 0, -1).tolist()
    elif distribution == 'duplicates':
        return np.random.choice([1, 2, 3, 4, 5], size=size).tolist()
    else:
        raise ValueError("Unknown data distribution type.")

# Step 4: Measure performance
def measure_performance(sorting_func, data):
    with timer() as t:
        if sorting_func == heapsort:
            sorting_func(data)
        else:
            sorted_data = sorting_func(data)
    return t()

# Step 5: Collect performance data
algorithms = {
    'quicksort': quicksort,
    'mergesort': mergesort,
    'heapsort': heapsort,
    'bubble_sort': bubble_sort,
    'insertion_sort': insertion_sort
}
distributions = ['random', 'partially_sorted', 'reverse_sorted', 'duplicates']

performance_data = []

for algo_name, algo_func in algorithms.items():
    for dist in distributions:
        print(f"Running {algo_name} on {dist} data...")
        data = generate_data(dist)
        time_taken = measure_performance(algo_func, data.copy())
        performance_data.append({
            'algorithm': algo_name,
            'distribution': dist,
            'time_seconds': time_taken
        })

# Step 6: Plot results
for algo_name in algorithms.keys():
    times = [entry['time_seconds'] for entry in performance_data if entry['algorithm'] == algo_name]
    plt.plot(distributions, times, label=algo_name)

plt.ylabel('Time (seconds)')
plt.xlabel('Data Distribution')
plt.title('Sorting Algorithm Performance')
plt.legend()
plt.savefig('/app/sorting_performance.png')
plt.close()

# Step 7: Write results to JSON
output = {
    "performance_data": performance_data
}
with open('/app/output.json', 'w') as f:
    json.dump(output, f)

print("Experiment completed. Results saved to /app/output.json and /app/sorting_performance.png")
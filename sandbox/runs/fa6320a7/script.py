import numpy as np
import time
import matplotlib.pyplot as plt
from scipy import stats
import json  # FIX: Import the json module for saving results

class HashTableQuadratic:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.counts = [0] * size

    def _hash(self, key):
        return key % self.size

    def insert(self, key):
        index = self._hash(key)
        step = 1
        accesses = 0
        while self.table[index] is not None:
            index = (index + step ** 2) % self.size
            step += 1
            accesses += 1
        self.table[index] = key
        accesses += 1
        return accesses

    def search(self, key):
        index = self._hash(key)
        step = 1
        accesses = 0
        while self.table[index] is not None and self.table[index] != key:
            index = (index + step ** 2) % self.size
            step += 1
            accesses += 1
        accesses += 1
        return accesses, self.table[index] == key

class HashTableQuadraticSST(HashTableQuadratic):
    # Placeholder for SST logic; currently equivalent to HashTableQuadratic
    def __init__(self, size):
        super().__init__(size)

# Synthetic data generation parameters
load_factors = [0.5, 0.75, 0.9, 0.95]
table_size = 1000
runs = 30

# Prepare results
results = {
    "quadratic": {"ram_accesses": {}, "search_times": {}},
    "sst": {"ram_accesses": {}, "search_times": {}}
}

print("Starting experiment...")
for load_factor in load_factors:
    num_keys = int(load_factor * table_size)
    total_accesses_quad = []
    total_accesses_sst = []
    total_search_times_quad = []
    total_search_times_sst = []
    
    for _ in range(runs):
        keys = np.random.choice(range(10000), num_keys, replace=False)
        
        # Quadratic probing only
        hash_table_quad = HashTableQuadratic(table_size)
        start_time = time.time()
        accesses_quad = sum(hash_table_quad.insert(key) for key in keys)
        end_time = time.time()
        total_accesses_quad.append(accesses_quad)
        total_search_times_quad.append(end_time - start_time)
        
        # Quadratic probing with SST
        hash_table_sst = HashTableQuadraticSST(table_size)
        start_time = time.time()
        accesses_sst = sum(hash_table_sst.insert(key) for key in keys)
        end_time = time.time()
        total_accesses_sst.append(accesses_sst)
        total_search_times_sst.append(end_time - start_time)
        
    results['quadratic']['ram_accesses'][load_factor] = {
        "average": np.mean(total_accesses_quad),
        "std_dev": np.std(total_accesses_quad)
    }
    results['quadratic']['search_times'][load_factor] = {
        "average": np.mean(total_search_times_quad),
        "std_dev": np.std(total_search_times_quad)
    }
    results['sst']['ram_accesses'][load_factor] = {
        "average": np.mean(total_accesses_sst),
        "std_dev": np.std(total_accesses_sst)
    }
    results['sst']['search_times'][load_factor] = {
        "average": np.mean(total_search_times_sst),
        "std_dev": np.std(total_search_times_sst)
    }

    t_stat, p_value = stats.ttest_rel(total_accesses_quad, total_accesses_sst)
    results['ram_accesses_p_value'] = p_value

    t_stat, p_value = stats.ttest_rel(total_search_times_quad, total_search_times_sst)
    results['search_times_p_value'] = p_value

print("Saving results to /app/output.json...")
with open("/app/output.json", "w") as f:
    json.dump(results, f)

print("Generating and saving plot to /app/plot.png...")
fig, ax = plt.subplots()
ax.errorbar(load_factors, [results['quadratic']['ram_accesses'][lf]["average"] for lf in load_factors],
            yerr=[results['quadratic']['ram_accesses'][lf]["std_dev"] for lf in load_factors],
            label='Quadratic Probing', fmt='-o')
ax.errorbar(load_factors, [results['sst']['ram_accesses'][lf]["average"] for lf in load_factors],
            yerr=[results['sst']['ram_accesses'][lf]["std_dev"] for lf in load_factors],
            label='Quadratic + SST', fmt='-o')
ax.set_xlabel('Load Factor')
ax.set_ylabel('Average RAM Accesses')
ax.set_title('RAM Accesses vs Load Factors')
ax.legend()
plt.savefig('/app/plot.png')
print("Experiment completed.")
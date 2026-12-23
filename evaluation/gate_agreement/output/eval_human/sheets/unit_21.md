# Eenheid 21

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Learned index structures versus B-trees for in-memory range lookups on synthetic key distributions

**Hypothese:** The performance gain of learned index structures over B-trees could be further increased by implementing the index in a native language (C++/Rust), achieving closer to the 9.8x speedup under the same synthetic key distributions.

**Onderzoeksvraag:** Does implementing learned index structures in a native language like C++ or Rust lead to a performance gain, potentially achieving closer to the 9.8x speedup over B-trees under synthetic key distributions?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Generate synthetic datasets: Use numpy to create synthetic key distributions (uniform, normal, exponential) with sizes 1M and 10M keys.
2. 2. Implement learned index structure in C++: Develop a C++ implementation of the learned index structure using the same architecture as in experiment 1 (learned empirical-CDF table + local binary search) while interfacing with Python using pybind11.
3. 3. Implement B-trees in Python for comparison: Ensure implementation matches settings from experiment 1 (leaf_size=128, fanout=32).
4. 4. Configure experimental setup: Use identical range query workloads as experiment 1, with range sizes from 1 to 10,000, ensuring the task complexity remains constant for comparison.
5. 5. Integrate the C++ based learned index structure with the benchmarking setup: Ensure seamless operation within the Python environment for consistent testing alongside the B-tree implementation.
6. 6. Benchmark setup: For each index structure and dataset combination, perform range lookup operations, measuring throughput in queries per second over 12 iterations per condition, each handling 5000 queries.
7. 7. Data analysis: Compute and compare the average throughput and standard deviation across conditions, focusing on differences in performance relative to the B-tree baseline.
8. 8. Perform statistical analysis: Use a paired t-test to determine if the learned index structure implemented in C++ shows a statistically significant improvement in throughput over the B-tree, aiming to confirm if the 9.8x speedup is approached.
9. 9. Validate experiment integrity: Ensure both index structures exhibit correct behavior according to literature benchmarks and standard expectations for the respective algorithms.

**Verwachte output:** Published results detailing any increased performance of learned index structures implemented in C++ relative to B-trees, with statistical confidence regarding the significance of throughput improvements.

**Dataset (motivatie):** Synthetic datasets are sufficient to test this hypothesis because we are interested in the performance characteristics under controlled key distributions, which synthetic data can accurately provide.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)", "experiment": {"distributions": ["uniform", "normal", "exponential"], "dataset_sizes": [1000000, 10000000], "range_sizes": [1, 10, 100, "... (2 van 5 items weggelaten; mean=2222.2, min=1, max=10000)"], "iterations_per_condition": 12, "queries_per_iteration_total": 5000, "queries_per_range_per_iteration": 1000, "btree": {"leaf_size": 128, "fanout": 32}, "learned_index": {"type": "C++ learned empirical-CDF table + local binary search", "n_bins": 65536}, "paired_test_alpha": 0.05, "protocol_reference_experiment": 1, "implementation_backend_used": "cpp_pybind11", "cpp_compiler": "/usr/bin/g++", "cpp_module_build": {"compile_seconds": 5.6326, "compile_cmd": "/usr/bin/g++ -O3 -Wall -shared -std=c++17 -fPIC /tmp/tmp70l3e6fk/learned_index_cpp.cpp -o /tmp/tmp70l3e6fk/learned_index_cpp.cpython-311-x86_64-linux-gnu.so -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/include/python3.11", "stderr_tail": ""}, "compiler_setup": {"initial_compiler": null, "installed": true, "commands": [{"cmd": "apt-get update", "returncode": 0, "seconds": 3.157, "stderr_tail": ""}, {"cmd": "apt-get install -y g++", "returncode": 0, "seconds": 11.4735, "stderr_tail": "40 /usr/local/lib/site_perl) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 8, <STDIN> line 43.)\ndebconf: falling back to frontend: Teletype\ndebconf: unable to initialize frontend: Teletype\ndebconf: (This frontend requires a controlling tty.)\ndebconf: falling back to frontend: Noninteractive\n"}], "final_compiler": "/usr/bin/g++"}}, "dataset_inspection": [{"distribution": "uniform", "n_keys": 1000000, "generation_seconds": 0.0252, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86, "approx_unique_ratio": 1.0}, {"distribution": "uniform", "n_keys": 10000000, "generation_seconds": 0.3684, "min_key": 0, "max_key": 1000009999998, "mean_key": 499922489782.4877, "std_key": 288696200381.1611, "q01": 9988122807.05, "q50": 500021351365.5, "q99": 990017639873.96, "approx_unique_ratio": 1.0}, {"distribution": "normal", "n_keys": 1000000, "generation_seconds": 0.0404, "min_key": 0, "max_key": 1000000999998, "mean_key": 404993759806.1229, "std_key": 121374287724.7021, "q01": 122626202251.6, "q50": 404917109752.5, "q99": 687516646043.49, "approx_unique_ratio": 1.0}, "... (3 van 6 items weggelaten)"], "results": {"mixed_workload_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 1, "queries_total": 5000, "btree_mixed_qps": 37775.4354, "learned_mixed_qps": 6714690.1302, "speedup": 177.7528, "btree_total_seconds": 0.1324, "learned_total_seconds": 0.0007, "btree_build_seconds": 0.0056, "learned_build_seconds": 0.003, "checksums_equal": true, "backend": "cpp_pybind11"}, {"distribution": "uniform", "n_keys": 1000000, "run": 2, "queries_total": 5000, "btree_mixed_qps": 37818.2646, "learned_mixed_qps": 6310748.8437, "speedup": 166.8704, "btree_total_seconds": 0.1322, "learned_total_seconds": 0.0008, "btree_build_seconds": 0.0056, "learned_build_seconds": 0.003, "checksums_equal": true, "backend": "cpp_pybind11"}, {"distribution": "uniform", "n_keys": 1000000, "run": 3, "queries_total": 5000, "btree_mixed_qps": 38102.2774, "learned_mixed_qps": 6264086.3628, "speedup": 164.4019, "btree_total_seconds": 0.1312, "learned_total_seconds": 0.0008, "btree_build_seconds": 0.0056, "learned_build_seconds": 0.003, "checksums_equal": true, "backend": "cpp_pybind11"}, "... (69 van 72 items weggelaten)"], "range_level_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 1, "queries": 1000, "btree_qps": 257600.3701, "learned_qps": 6998439.3472, "speedup": 27.1678, "btree_seconds": 0.0039, "learned_seconds": 0.0001}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 10, "queries": 1000, "btree_qps": 264764.1071, "learned_qps": 7450287.9519, "speedup": 28.1393, "btree_seconds": 0.0038, "learned_seconds": 0.0001}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 100, "queries": 1000, "btree_qps": 211390.4801, "learned_qps": 6779293.324, "speedup": 32.07, "btree_seconds": 0.0047, "learned_seconds": 0.0001}, "... (357 van 360 items weggelaten)"], "condition_summaries": [{"distribution": "uniform", "n_keys": 1000000, "btree_mixed_qps": {"mean": 37967.1782, "std": 259.4951, "min": 37424.7371, "max": 38430.3496, "n": 12}, "learned_mixed_qps": {"mean": 6452730.6533, "std": 191147.1983, "min": 6233722.193, "max": 6725727.522, "n": 12}, "speedup": {"mean": 169.956, "std": 4.916, "min": 164.0116, "max": 177.7528, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 6414763.4751, "std_diff": 191091.4132, "t_stat": 116.2867, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 6080652.3071, "std_diff": 190615.0339, "t_stat": 110.5054, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, {"distribution": "uniform", "n_keys": 10000000, "btree_mixed_qps": {"mean": 32918.9155, "std": 2314.3122, "min": 26574.9439, "max": 34631.2212, "n": 12}, "learned_mixed_qps": {"mean": 2803845.2286, "std": 269062.8232, "min": 2366916.5661, "max": 3135684.8453, "n": 12}, "speedup": {"mean": 85.2901, "std": 7.1057, "min": 73.0232, "max": 97.9985, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 2770926.3131, "std_diff": 267805.2906, "t_stat": 35.8423, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 2481239.8568, "std_diff": 257372.1859, "t_stat": 33.3963, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, {"distribution": "normal", "n_keys": 1000000, "btree_mixed_qps": {"mean": 36158.324, "std": 1746.0872, "min": 32467.2936, "max": 37298.1325, "n": 12}, "learned_mixed_qps": {"mean": 5501916.007, "std": 374723.9017, "min": 4704284.0021, "max": 5917005.7125, "n": 12}, "speedup": {"mean": 152.0553, "std": 4.6704, "min": 144.893, "max": 159.3792, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 5465757.683, "std_diff": 373114.322, "t_stat": 50.7457, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 5147564.4318, "std_diff": 359005.0444, "t_stat": 49.6697, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, "... (3 van 6 items weggelaten)"], "overall_summary": {"btree_mixed_qps": {"mean": 34868.3348, "std": 2307.5024, "min": 26574.9439, "max": 38430.3496, "n": 72}, "learned_mixed_qps": {"mean": 3968057.7132, "std": 1629591.6941, "min": 2066330.874, "max": 6725727.522, "n": 72}, "speedup": {"mean": 111.7928, "std": 39.9109, "min": 62.373, "max": 177.7528, "n": 72}}, "per_range_summary": [{"distribution": "uniform", "n_keys": 1000000, "range_size": 1, "btree_qps": {"mean": 262208.475, "std": 9247.1392, "min": 249471.7436, "max": 281052.9819, "n": 12}, "learned_qps": {"mean": 6314469.3877, "std": 283787.2385, "min": 5989566.1786, "max": 6998439.3472, "n": 12}, "speedup": {"mean": 24.0986, "std": 1.1666, "min": 22.8033, "max": 27.1678, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 10, "btree_qps": {"mean": 275688.2135, "std": 7552.5488, "min": 264764.1071, "max": 287390.594, "n": 12}, "learned_qps": {"mean": 7010388.1792, "std": 513662.5429, "min": 5878445.505, "max": 7504634.1071, "n": 12}, "speedup": {"mean": 25.4356, "std": 1.8561, "min": 21.3782, "max": 28.1393, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 100, "btree_qps": {"mean": 211522.7187, "std": 5184.0203, "min": 203453.2941, "max": 219209.2159, "n": 12}, "learned_qps": {"mean": 6758497.1409, "std": 478702.5928, "min": 5589433.7363, "max": 7315449.4969, "n": 12}, "speedup": {"mean": 31.96, "std": 2.2511, "min": 26.3272, "max": 34.3381, "n": 12}}, "... (27 van 30 items weggelaten)"]}, "statistical_tests": {"overall_learned_gt_btree": {"n": 72, "mean_diff": 3933189.3784, "std_diff": 1627672.6363, "t_stat": 20.5043, "p_value": 0.0, "alternative": "greater"}, "overall_learned_gt_9_8x_btree": {"n": 72, "mean_diff": 3626348.0325, "std_diff": 1610828.8771, "t_stat": 19.1023, "p_value": 0.0, "alternative": "greater"}, "condition_level_multiple_correction": "Holm correction applied separately for H1: learned>btree and H1: learned>9.8*btree"}, "hypothesis_result": {"supported": true, "approaches_9_8x_supported": true, "research_question_answer": "yes", "interpretation": "C++ learned index significantly outperforms Python B-tree baseline and exceeds 9.8x overall.", "sanity_valid": true}, "sanity_checks": [{"name": "exactness_uniform_1000000", "passes": true, "details": "Sampled queries match NumPy ground truth for both index structures"}, {"name": "exactness_uniform_10000000", "passes": true, "details": "Sampled queries match NumPy ground truth for both index structures"}, {"name": "exactness_normal_1000000", "passes": true, "details": "Sampled queries match NumPy ground truth for both index structures"}, "... (7 van 10 items weggelaten)"], "training_convergence": {"not_applicable": true, "reason": "Geen epoch-gebaseerde modeltraining in dit index-benchmarkexperiment."}, "deviations": [], "warnings": ["Resultaten vergelijken een C++ learned index met een Python B-tree; dit kwantificeert geen verschil t.o.v. een geoptimaliseerde native B-tree implementatie.", "Alleen synthetische distributies gebruikt; generaliseerbaarheid naar update-heavy/concurrente workloads blijft beperkt."], "runtime_seconds": 35.1347}
```

## Stdout (laatste 3000 tekens)

```
ps, speedup=79.31x, checksums=True, elapsed=0.160s
    run 09/12: B=34,003 qps, L=2,547,335 qps, speedup=74.92x, checksums=True, elapsed=0.150s
    run 10/12: B=34,011 qps, L=2,653,304 qps, speedup=78.01x, checksums=True, elapsed=0.149s
    run 11/12: B=33,708 qps, L=2,622,912 qps, speedup=77.81x, checksums=True, elapsed=0.151s
    run 12/12: B=32,609 qps, L=2,530,797 qps, speedup=77.61x, checksums=True, elapsed=0.156s

[CONDITION] dist=exponential, n=1000000
  generated in 0.035s
  build times B-tree=0.0047s, learned_cpp=0.0036s
  exactness True
    run 01/12: B=32,164 qps, L=3,488,470 qps, speedup=108.46x, checksums=True, elapsed=0.157s
    run 02/12: B=33,578 qps, L=3,497,758 qps, speedup=104.17x, checksums=True, elapsed=0.151s
    run 03/12: B=36,764 qps, L=4,857,496 qps, speedup=132.12x, checksums=True, elapsed=0.137s
    run 04/12: B=35,862 qps, L=4,261,463 qps, speedup=118.83x, checksums=True, elapsed=0.141s
    run 05/12: B=36,700 qps, L=4,531,399 qps, speedup=123.47x, checksums=True, elapsed=0.138s
    run 06/12: B=36,577 qps, L=4,419,557 qps, speedup=120.83x, checksums=True, elapsed=0.138s
    run 07/12: B=34,914 qps, L=4,363,942 qps, speedup=124.99x, checksums=True, elapsed=0.145s
    run 08/12: B=36,004 qps, L=4,497,216 qps, speedup=124.91x, checksums=True, elapsed=0.140s
    run 09/12: B=36,477 qps, L=4,809,422 qps, speedup=131.85x, checksums=True, elapsed=0.139s
    run 10/12: B=36,717 qps, L=4,990,712 qps, speedup=135.92x, checksums=True, elapsed=0.138s
    run 11/12: B=36,275 qps, L=4,372,124 qps, speedup=120.53x, checksums=True, elapsed=0.139s
    run 12/12: B=32,638 qps, L=3,846,648 qps, speedup=117.86x, checksums=True, elapsed=0.155s

[CONDITION] dist=exponential, n=10000000
  generated in 0.468s
  build times B-tree=0.0493s, learned_cpp=0.0581s
  exactness True
    run 01/12: B=33,737 qps, L=2,256,991 qps, speedup=66.90x, checksums=True, elapsed=0.151s
    run 02/12: B=33,643 qps, L=2,164,932 qps, speedup=64.35x, checksums=True, elapsed=0.151s
    run 03/12: B=33,791 qps, L=2,155,002 qps, speedup=63.77x, checksums=True, elapsed=0.151s
    run 04/12: B=33,613 qps, L=2,096,562 qps, speedup=62.37x, checksums=True, elapsed=0.152s
    run 05/12: B=34,214 qps, L=2,284,109 qps, speedup=66.76x, checksums=True, elapsed=0.149s
    run 06/12: B=33,999 qps, L=2,216,845 qps, speedup=65.20x, checksums=True, elapsed=0.150s
    run 07/12: B=33,996 qps, L=2,221,574 qps, speedup=65.35x, checksums=True, elapsed=0.150s
    run 08/12: B=31,813 qps, L=2,081,242 qps, speedup=65.42x, checksums=True, elapsed=0.160s
    run 09/12: B=33,859 qps, L=2,269,523 qps, speedup=67.03x, checksums=True, elapsed=0.150s
    run 10/12: B=33,268 qps, L=2,142,466 qps, speedup=64.40x, checksums=True, elapsed=0.153s
    run 11/12: B=33,608 qps, L=2,161,565 qps, speedup=64.32x, checksums=True, elapsed=0.152s
    run 12/12: B=32,954 qps, L=2,066,331 qps, speedup=62.70x, checksums=True, elapsed=0.155s

[ANALYSIS]
[PLOT] saved /app/plot.png
[DONE] runtime 35.13466705199994

```

## Code

```python
import json, os, time, traceback, bisect, shutil, subprocess, sysconfig, tempfile, importlib.util, gc
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from sklearn.utils import check_random_state
import pybind11

OUTPUT_PATH='/app/output.json'
PLOT_PATH='/app/plot.png'


def safe_json_dump(obj,path):
    with open(path,'w') as f:
        json.dump(obj,f,indent=2)


def ensure_cpp_compiler():
    compiler = shutil.which('g++') or shutil.which('clang++') or shutil.which('c++')
    info={'initial_compiler':compiler,'installed':False,'commands':[]}
    if compiler:
        return compiler, info
    print('[SETUP] No C++ compiler found. Installing g++ via apt-get...')
    cmds=[['apt-get','update'],['apt-get','install','-y','g++']]
    for cmd in cmds:
        t0=time.perf_counter()
        res=subprocess.run(cmd,capture_output=True,text=True)
        dt=time.perf_counter()-t0
        info['commands'].append({'cmd':' '.join(cmd),'returncode':res.returncode,'seconds':dt,'stderr_tail':res.stderr[-300:] if res.stderr else ''})
        print(f"[SETUP] {' '.join(cmd)} -> rc={res.returncode} in {dt:.1f}s")
        if res.returncode!=0:
            raise RuntimeError(f"Command failed: {' '.join(cmd)}; stderr={res.stderr[:500]}")
    compiler = shutil.which('g++') or shutil.which('clang++') or shutil.which('c++')
    if not compiler:
        raise RuntimeError('Compiler installation appeared successful but no compiler found in PATH.')
    info['installed']=True
    info['final_compiler']=compiler
    return compiler, info


def build_cpp_module(compiler):
    cpp_code=r'''
#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <vector>
#include <algorithm>
#include <stdexcept>
#include <cstdint>
namespace py = pybind11;

class LearnedCDFIndexCpp {
public:
    LearnedCDFIndexCpp(py::array_t<long long, py::array::c_style | py::array::forcecast> keys_in, long long n_bins)
        : n_bins_(n_bins) {
        auto buf = keys_in.request();
        if (buf.ndim != 1) throw std::runtime_error("keys must be 1D");
        n_ = static_cast<long long>(buf.shape[0]);
        if (n_ <= 0) throw std::runtime_error("keys cannot be empty");
        long long* ptr = static_cast<long long*>(buf.ptr);
        keys_.assign(ptr, ptr + n_);
        min_k_ = keys_.front();
        max_k_ = keys_.back();
        span_ = std::max<long long>(1, max_k_ - min_k_ + 1);

        std::vector<long long> counts(n_bins_, 0);
        for (long long i = 0; i < n_; ++i) {
            long long b = ((keys_[i] - min_k_) * n_bins_) / span_;
            if (b < 0) b = 0;
            if (b >= n_bins_) b = n_bins_ - 1;
            counts[b]++;
        }

        offsets_.resize(n_bins_ + 1);
        offsets_[0] = 0;
        for (long long i = 0; i < n_bins_; ++i) {
            offsets_[i + 1] = offsets_[i] + counts[i];
        }
    }

    long long range_count(long long low, long long high) const {
        long long l = lower_bound_global(low);
        long long r = upper_bound_global(high);
        long long c = r - l;
        return c > 0 ? c : 0;
    }

    long long batch_range_count_checksum(py::array_t<long long, py::array::c_style | py::array::forcecast> lows,
                                         py::array_t<long long, py::array::c_style | py::array::forcecast> highs) const {
        auto bl = lows.request();
        auto bh = highs.request();
        if (bl.ndim != 1 || bh.ndim != 1 || bl.shape[0] != bh.shape[0]) {
            throw std::runtime_error("lows/highs must be 1D and equal length");
        }
        long long m = static_cast<long long>(bl.shape[0]);
        long long* lp = static_cast<long long*>(bl.ptr);
        long long* hp = static_cast<long long*>(bh.ptr);
        long long checksum = 0;
        for (long long i = 0; i < m; ++i) {
            long long l = lower_bound_global(lp[i]);
            long long r = upper_bound_global(hp[i]);
            long long c = r - l;
            if (c > 0) checksum += c;
        }
        return checksum;
    }

private:
    inline long long clamp_bin(long long key) const {
        long long b = ((key - min_k_) * n_bins_) / span_;
        if (b < 0) return 0;
        if (b >= n_bins_) return n_bins_ - 1;
        return b;
    }

    inline long long lower_bound_global(long long key) const {
        long long b = clamp_bin(key);
        long long lo = offsets_[b];
        long long hi = offsets_[b + 1];
        auto it = std::lower_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    inline long long upper_bound_global(long long key) const {
        long long b = clamp_bin(key);
        long long lo = offsets_[b];
        long long hi = offsets_[b + 1];
        auto it = std::upper_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    std::vector<long long> keys_;
    std::vector<long long> offsets_;
    long long n_ = 0;
    long long n_bins_ = 65536;
    long long min_k_ = 0;
    long long max_k_ = 0;
    long long span_ = 1;
};

PYBIND11_MODULE(learned_index_cpp, m) {
    py::class_<LearnedCDFIndexCpp>(m, "LearnedCDFIndexCpp")
        .def(py::init<py::array_t<long long, py::array::c_style | py::array::forcecast>, long long>(), py::arg("keys"), py::arg("n_bins") = 65536)
        .def("range_count", &LearnedCDFIndexCpp::range_count)
        .def("batch_range_count_checksum", &LearnedCDFIndexCpp::batch_range_count_checksum);
}
'''
    with tempfile.TemporaryDirectory() as td:
        cpp_path=os.path.join(td,'learned_index_cpp.cpp')
        with open(cpp_path,'w') as f:
            f.write(cpp_code)
        so_path=os.path.join(td,'learned_index_cpp'+sysconfig.get_config_var('EXT_SUFFIX'))
        cmd=[compiler,'-O3','-Wall','-shared','-std=c++17','-fPIC',cpp_path,'-o',so_path,f'-I{pybind11.get_include()}',f"-I{pybind11.get_include(user=True)}",f"-I{sysconfig.get_paths()['include']}"]
        print('[BUILD] compiling C++ pybind11 module...')
        t0=time.perf_counter()
        res=subprocess.run(cmd,capture_output=True,text=True)
        dt=time.perf_counter()-t0
        print(f'[BUILD] compile rc={res.returncode} in {dt:.2f}s')
        if res.returncode!=0:
            raise RuntimeError('C++ compile failed: '+res.stderr[:1000])
        spec=importlib.util.spec_from_file_location('learned_index_cpp',so_path)
        mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    return mod, {'compile_seconds':dt,'compile_cmd':' '.join(cmd),'stderr_tail':res.stderr[-300:] if res.stderr else ''}


class BTreeNode:
    __slots__=('leaf','keys','children','next_leaf','max_key')

    def __init__(self,leaf):
        self.leaf=leaf
        self.keys=None
        self.children=None
        self.next_leaf=None
        self.max_key=None


class BTreeIndex:
    def __init__(self,sorted_keys,leaf_size=128,fanout=32):
        self.leaf_size=int(leaf_size)
        self.fanout=int(fanout)
        self.root=self._build(sorted_keys)

    def _build(self,keys):
        leaves=[]
        for i in range(0,len(keys),self.leaf_size):
            node=BTreeNode(True)
            arr=keys[i:i+self.leaf_size]
            node.keys=arr
            node.max_key=int(arr[-1])
            if leaves:
                leaves[-1].next_leaf=node
            leaves.append(node)

        level=leaves
        while len(level)>1:
            nxt=[]
            for i in range(0,len(level),self.fanout):
                grp=level[i:i+self.fanout]
                p=BTreeNode(False)
                p.children=grp
                p.keys=[c.max_key for c in grp[:-1]]
                p.max_key=grp[-1].max_key
                nxt.append(p)
            level=nxt
        return level[0]

    def _lower_bound(self,key):
        node=self.root
        while not node.leaf:
            idx=bisect.bisect_left(node.keys,key)
            node=node.children[idx]
        pos=int(np.searchsorted(node.keys,key,side='left'))
        return node,pos

    def range_count(self,low,high):
        node,pos=self._lower_bound(low)
        cnt=0
        while node is not None:
            arr=node.keys
            if pos>=len(arr):
                node=node.next_leaf
                pos=0
                continue
            if arr[pos]>high:
                break
            hi=int(np.searchsorted(arr,high,side='right'))
            cnt += hi-pos
            if hi < len(arr):
                break
            node=node.next_leaf
            pos=0
        return cnt


def generate_synthetic_keys(distribution,n,seed):
    rng=np.random.default_rng(seed)
    if distribution=='uniform':
        x=rng.random(n)
    elif distribution=='normal':
        x=rng.normal(0.5,0.15,size=n)
    elif distribution=='exponential':
        x=rng.exponential(0.2,size=n)
    else:
        raise ValueError(distribution)

    x=np.clip(x,0,None)
    x=np.sort(x)
    norm=(x-x[0])/(x[-1]-x[0]+1e-12)
    keys=(norm*1_000_000_000_000).astype(np.int64)
    keys=np.maximum.accumulate(keys + np.arange(n,dtype=np.int64))
    return keys


def make_query_groups(keys, range_sizes, total_queries, seed):
    assert total_queries % len(range_sizes)==0
    per_range = total_queries // len(range_sizes)
    rng = check_random_state(seed)
    out={}
    n=len(keys)
    for r in range_sizes:
        starts = rng.randint(0, n-r-1, size=per_range, dtype=np.int64)
        lows = keys[starts]
        highs = keys[starts + r]
        out[int(r)] = (lows.astype(np.int64), highs.astype(np.int64))
    return out


def benchmark_btree(index_obj,lows,highs):
    t0=time.perf_counter()
    checksum=0
    for i in range(len(lows)):
        checksum += index_obj.range_count(int(lows[i]), int(highs[i]))
    dt=time.perf_counter()-t0
    return len(lows)/dt, checksum, dt


def benchmark_learned(index_obj,lows,highs):
    t0=time.perf_counter()
    checksum = int(index_obj.batch_range_count_checksum(lows,highs))
    dt=time.perf_counter()-t0
    return len(lows)/dt, checksum, dt


def summarize(arr):
    a=np.asarray(arr,dtype=float)
    return {
        'mean':float(np.mean(a)),
        'std':float(np.std(a,ddof=1)) if len(a)>1 else 0.0,
        'min':float(np.min(a)),
        'max':float(np.max(a)),
        'n':int(len(a)),
    }


def paired_t_greater(a,b,multiplier=1.0):
    a=np.asarray(a,dtype=float)
    b=np.asarray(b,dtype=float)
    d=a-multiplier*b
    n=len(d)
    mean_d=float(np.mean(d)) if n else None
    if n<2:
        return {'n':int(n),'mean_diff':mean_d,'std_diff':None,'t_stat':None,'p_value':None,'alternative':'greater'}
    std_d=float(np.std(d,ddof=1))
    if std_d==0:
        t_stat=float('inf') if mean_d>0 else (float('-inf') if mean_d<0 else 0.0)
        p=0.0 if mean_d>0 else 1.0
    else:
        t_stat=mean_d/(std_d/np.sqrt(n))
        p=float(1.0-stats.t.cdf(t_stat,df=n-1))
    return {'n':int(n),'mean_diff':mean_d,'std_diff':std_d,'t_stat':float(t_stat),'p_value':float(p),'alternative':'greater'}


def holm(pvals):
    p=np.asarray(pvals,dtype=float)
    m=len(p)
    order=np.argsort(p)
    adj=np.empty(m,float)
    run=0.0
    for rank,idx in enumerate(order):
        val=min(1.0,(m-rank)*p[idx])
        run=max(run,val)
        adj[idx]=run
    return adj.tolist()


warnings=[]
deviations=[]
sanity=[]
dataset_inspection=[]
run_records=[]
range_records=[]

experiment={
    'distributions':['uniform','normal','exponential'],
    'dataset_sizes':[1_000_000,10_000_000],
    'range_sizes':[1,10,100,1000,10000],
    'iterations_per_condition':12,
    'queries_per_iteration_total':5000,
    'queries_per_range_per_iteration':1000,
    'btree':{'leaf_size':128,'fanout':32},
    'learned_index':{'type':'C++ learned empirical-CDF table + local binary search','n_bins':65536},
    'paired_test_alpha':0.05,
    'protocol_reference_experiment':1,
}

base={
    'dataset_used':'synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)',
    'experiment':experiment,
    'dataset_inspection':dataset_inspection,
    'results':{},
    'statistical_tests':{},
    'hypothesis_result':{},
    'sanity_checks':sanity,
    'training_convergence':{'not_applicable':True,'reason':'Geen epoch-gebaseerde modeltraining in dit index-benchmarkexperiment.'},
    'deviations':deviations,
    'warnings':warnings,
}
safe_json_dump(base,OUTPUT_PATH)


def write_progress():
    out=dict(base)
    out['results']={'mixed_workload_per_run':run_records,'range_level_per_run':range_records}
    out['progress']={'completed_runs':len(run_records),'completed_range_rows':len(range_records)}
    out['warnings']=warnings
    safe_json_dump(out,OUTPUT_PATH)


try:
    t_global=time.perf_counter()

    compiler, compiler_info = ensure_cpp_compiler()
    cpp_mod, build_info = build_cpp_module(compiler)
    LearnedImpl = cpp_mod.LearnedCDFIndexCpp
    print('[SETUP] C++ backend ready:', compiler)

    # warm-up
    wk=generate_synthetic_keys('uniform',200_000,1)
    widx=LearnedImpl(wk,65536)
    qg=make_query_groups(wk,[1,10,100,1000,10000],5000,77)
    for r,(l,h) in qg.items():
        _=widx.batch_range_count_checksum(l,h)
    del wk,widx,qg
    gc.collect()
    print('[WARMUP] done')

    for dist in experiment['distributions']:
        for n_keys in experiment['dataset_sizes']:
            print(f"\n[CONDITION] dist={dist}, n={n_keys}")
            t0=time.perf_counter()
            keys=generate_synthetic_keys(dist,n_keys,123)
            gen_s=time.perf_counter()-t0
            dataset_inspection.append({
                'distribution':dist,
                'n_keys':int(n_keys),
                'generation_seconds':float(gen_s),
                'min_key':int(keys[0]),
                'max_key':int(keys[-1]),
                'mean_key':float(np.mean(keys)),
                'std_key':float(np.std(keys)),
                'q01':float(np.quantile(keys,0.01)),
                'q50':float(np.quantile(keys,0.5)),
                'q99':float(np.quantile(keys,0.99)),
                'approx_unique_ratio':float(len(np.unique(keys[:min(len(keys),200000)]))/min(len(keys),200000)),
            })
            print(f"  generated in {gen_s:.3f}s")

            t0=time.perf_counter()
            btree=BTreeIndex(keys,128,32)
            bt_build=time.perf_counter()-t0
            t0=time.perf_counter()
            learned=LearnedImpl(keys,65536)
            li_build=time.perf_counter()-t0
            print(f"  build times B-tree={bt_build:.4f}s, learned_cpp={li_build:.4f}s")

            sample_q=make_query_groups(keys, experiment['range_sizes'], 5000, 999)
            ok=True
            for r,(lows,highs) in sample_q.items():
                for i in range(100):
                    lo=int(lows[i])
                    hi=int(highs[i])
                    gt=int(np.searchsorted(keys,hi,side='right')-np.searchsorted(keys,lo,side='left'))
                    if btree.range_count(lo,hi)!=gt or learned.range_count(lo,hi)!=gt:
                        ok=False
                        break
                if not ok:
                    break
            sanity.append({'name':f'exactness_{dist}_{n_keys}','passes':bool(ok),'details':'Sampled queries match NumPy ground truth for both index structures'})
            print('  exactness',ok)

            for run in range(experiment['iterations_per_condition']):
                rt0=time.perf_counter()
                seed = 100000*run + (11 if dist=='uniform' else 29 if dist=='normal' else 47) + (0 if n_keys==1_000_000 else 1)
                query_groups = make_query_groups(keys, experiment['range_sizes'], experiment['queries_per_iteration_total'], seed)

                btot=0.0
                ltot=0.0
                bsum=0
                lsum=0
                totalq=0

                for r in experiment['range_sizes']:
                    lows,highs = query_groups[r]
                    bqps,bchk,bdt = benchmark_btree(btree,lows,highs)
                    lqps,lchk,ldt = benchmark_learned(learned,lows,highs)
                    totalq += len(lows)
                    btot += bdt
                    ltot += ldt
                    bsum += bchk
                    lsum += lchk
                    range_records.append({
                        'distribution':dist,
                        'n_keys':int(n_keys),
                        'run':int(run+1),
                        'range_size':int(r),
                        'queries':int(len(lows)),
                        'btree_qps':float(bqps),
                        'learned_qps':float(lqps),
                        'speedup':float(lqps/bqps),
                        'btree_seconds':float(bdt),
                        'learned_seconds':float(ldt),
                    })

                bmix = totalq / btot
                lmix = totalq / ltot
                sp = lmix / bmix
                run_records.append({
                    'distribution':dist,
                    'n_keys':int(n_keys),
                    'run':int(run+1),
                    'queries_total':int(totalq),
                    'btree_mixed_qps':float(bmix),
                    'learned_mixed_qps':float(lmix),
                    'speedup':float(sp),
                    'btree_total_seconds':float(btot),
                    'learned_total_seconds':float(ltot),
                    'btree_build_seconds':float(bt_build),
                    'learned_build_seconds':float(li_build),
                    'checksums_equal':bool(bsum==lsum),
                    'backend':'cpp_pybind11',
                })
                print(f"    run {run+1:02d}/12: B={bmix:,.0f} qps, L={lmix:,.0f} qps, speedup={sp:.2f}x, checksums={bsum==lsum}, elapsed={time.perf_counter()-rt0:.3f}s")
                write_progress()

            del keys, btree, learned
            gc.collect()

    print('\n[ANALYSIS]')
    df=pd.DataFrame(run_records)
    rdf=pd.DataFrame(range_records)

    cond_summ=[]
    pvals_gt1=[]
    pvals_gt98=[]
    for (dist,n_keys),g in df.groupby(['distribution','n_keys'],sort=False):
        t1=paired_t_greater(g['learned_mixed_qps'],g['btree_mixed_qps'],1.0)
        t98=paired_t_greater(g['learned_mixed_qps'],g['btree_mixed_qps'],9.8)
        pvals_gt1.append(t1['p_value'])
        pvals_gt98.append(t98['p_value'])
        cond_summ.append({
            'distribution':dist,
            'n_keys':int(n_keys),
            'btree_mixed_qps':summarize(g['btree_mixed_qps']),
            'learned_mixed_qps':summarize(g['learned_mixed_qps']),
            'speedup':summarize(g['speedup']),
            'paired_test_learned_gt_btree':t1,
            'paired_test_learned_gt_9_8x_btree':t98,
        })

    adj1=holm(pvals_gt1)
    adj98=holm(pvals_gt98)
    for i in range(len(cond_summ)):
        cond_summ[i]['paired_test_learned_gt_btree']['holm_adjusted_p_value']=float(adj1[i])
        cond_summ[i]['paired_test_learned_gt_btree']['reject_alpha_0_05_after_holm']=bool(adj1[i]<0.05)
        cond_summ[i]['paired_test_learned_gt_9_8x_btree']['holm_adjusted_p_value']=float(adj98[i])
        cond_summ[i]['paired_test_learned_gt_9_8x_btree']['reject_alpha_0_05_after_holm']=bool(adj98[i]<0.05)

    overall1=paired_t_greater(df['learned_mixed_qps'],df['btree_mixed_qps'],1.0)
    overall98=paired_t_greater(df['learned_mixed_qps'],df['btree_mixed_qps'],9.8)

    per_range=[]
    for (dist,n_keys,r),g in rdf.groupby(['distribution','n_keys','range_size'],sort=False):
        per_range.append({
            'distribution':dist,
            'n_keys':int(n_keys),
            'range_size':int(r),
            'btree_qps':summarize(g['btree_qps']),
            'learned_qps':summarize(g['learned_qps']),
            'speedup':summarize(g['speedup']),
        })

    checksum_ok=bool(df['checksums_equal'].all())
    sanity.append({'name':'checksums_equal_all_runs','passes':checksum_ok,'details':'Per-run aggregated counts match exactly between B-tree and learned index'})

    mean_sp=float(df['speedup'].mean())
    sanity.append({'name':'learned_faster_than_btree_mean','passes':bool(mean_sp>1.0),'details':{'overall_mean_speedup':mean_sp}})

    rs = rdf.groupby(['distribution','n_keys','range_size'])['btree_qps'].mean().reset_index()
    behavior=[]
    for (dist,n),g in rs.groupby(['distribution','n_keys']):
        q1=float(g[g['range_size']==1]['btree_qps'].iloc[0])
        qL=float(g[g['range_size']==10000]['btree_qps'].iloc[0])
        behavior.append({'distribution':dist,'n_keys':int(n),'qps_range1':q1,'qps_range10000':qL,'range1_gt_range10000':bool(q1>qL)})
    sanity.append({'name':'btree_expected_range_scaling','passes':bool(all(x['range1_gt_range10000'] for x in behavior)),'details':behavior})

    sanity.append({'name':'cpp_backend_available','passes':True,'details':{'compiler':compiler,'compile_info':build_info,'toolchain_info':compiler_info}})

    results={
        'mixed_workload_per_run':run_records,
        'range_level_per_run':range_records,
        'condition_summaries':cond_summ,
        'overall_summary':{
            'btree_mixed_qps':summarize(df['btree_mixed_qps']),
            'learned_mixed_qps':summarize(df['learned_mixed_qps']),
            'speedup':summarize(df['speedup']),
        },
        'per_range_summary':per_range,
    }

    statistical={
        'overall_learned_gt_btree':overall1,
        'overall_learned_gt_9_8x_btree':overall98,
        'condition_level_multiple_correction':'Holm correction applied separately for H1: learned>btree and H1: learned>9.8*btree',
    }

    primary_supported = overall1['p_value'] is not None and overall1['p_value']<0.05 and overall1['mean_diff']>0
    reaches_9_8 = overall98['p_value'] is not None and overall98['p_value']<0.05 and overall98['mean_diff']>0

    hypothesis={
        'supported':bool(primary_supported),
        'approaches_9_8x_supported':bool(reaches_9_8),
        'research_question_answer':'yes' if primary_supported else 'no',
        'interpretation':'C++ learned index significantly outperforms Python B-tree baseline' + (' and exceeds 9.8x overall.' if reaches_9_8 else ', but does not statistically exceed the 9.8x threshold overall.'),
        'sanity_valid':bool(all(x.get('passes',False) for x in sanity)),
    }

    warnings.append('Resultaten vergelijken een C++ learned index met een Python B-tree; dit kwantificeert geen verschil t.o.v. een geoptimaliseerde native B-tree implementatie.')
    warnings.append('Alleen synthetische distributies gebruikt; generaliseerbaarheid naar update-heavy/concurrente workloads blijft beperkt.')

    try:
        fig,axes=plt.subplots(1,2,figsize=(14,5))
        cdf=df.copy()
        cdf['condition']=cdf['distribution']+'-'+(cdf['n_keys']//1_000_000).astype(str)+'M'
        means=cdf.groupby('condition')[['btree_mixed_qps','learned_mixed_qps']].mean()
        errs=cdf.groupby('condition')[['btree_mixed_qps','learned_mixed_qps']].std(ddof=1).fillna(0)
        x=np.arange(len(means))
        w=0.35
        axes[0].bar(x-w/2,means['btree_mixed_qps'],w,yerr=errs['btree_mixed_qps'],label='B-tree (Python)',capsize=3)
        axes[0].bar(x+w/2,means['learned_mixed_qps'],w,yerr=errs['learned_mixed_qps'],label='Learned index (C++/pybind11)',capsize=3)
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(means.index,rotation=30,ha='right')
        axes[0].set_ylabel('Queries/s (mixed workload)')
        axes[0].set_title('Throughput by condition')
        axes[0].legend()

        spm=cdf.groupby('condition')['speedup'].mean()
        sps=cdf.groupby('condition')['speedup'].std(ddof=1).fillna(0)
        axes[1].bar(np.arange(len(spm)),spm.values,yerr=sps.values,color='tab:green',capsize=3)
        axes[1].axhline(1.0,color='black',linestyle='--',linewidth=1)
        axes[1].axhline(9.8,color='red',linestyle='--',linewidth=1,label='9.8x reference')
        axes[1].set_xticks(np.arange(len(spm)))
        axes[1].set_xticklabels(spm.index,rotation=30,ha='right')
        axes[1].set_ylabel('Speedup (learned / B-tree)')
        axes[1].set_title('Speedup by condition')
        axes[1].legend()
        plt.tight_layout()
        plt.savefig(PLOT_PATH,dpi=150)
        plt.close(fig)
        print('[PLOT] saved',PLOT_PATH)
    except Exception as pe:
        warnings.append(f'Plotting failed: {repr(pe)}')
        print('[WARN] plotting failed',pe)

    final={
        'dataset_used':base['dataset_used'],
        'experiment':{**experiment,'implementation_backend_used':'cpp_pybind11','cpp_compiler':compiler,'cpp_module_build':build_info,'compiler_setup':compiler_info},
        'dataset_inspection':dataset_inspection,
        'results':results,
        'statistical_tests':statistical,
        'hypothesis_result':hypothesis,
        'sanity_checks':sanity,
        'training_convergence':base['training_convergence'],
        'deviations':deviations,
        'warnings':warnings,
        'runtime_seconds':float(time.perf_counter()-t_global),
    }
    safe_json_dump(final,OUTPUT_PATH)
    print('[DONE] runtime',final['runtime_seconds'])

except Exception as e:
    tb=traceback.format_exc()
    warnings.append(f'Execution failed: {repr(e)}')
    warnings.append(tb)
    fail={
        'dataset_used':base['dataset_used'],
        'experiment':experiment,
        'dataset_inspection':dataset_inspection,
        'results':{'mixed_workload_per_run':run_records,'range_level_per_run':range_records},
        'statistical_tests':{},
        'hypothesis_result':{'supported':False,'research_question_answer':'inconclusive_due_runtime_error','sanity_valid':False},
        'sanity_checks':sanity,
        'training_convergence':base['training_convergence'],
        'deviations':deviations,
        'warnings':warnings,
    }
    safe_json_dump(fail,OUTPUT_PATH)
    print('[ERROR]',e)

```

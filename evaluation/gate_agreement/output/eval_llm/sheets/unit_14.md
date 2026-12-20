# Eenheid 14

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** TCP congestion control (Reno, CUBIC, BBR) under varying bandwidth-delay products and random loss in a discrete-event simulation

**Hypothese:** BBR, CUBIC, and Reno exhibit distinct throughput and latency performance metrics in a simulated environment under controlled bandwidth-delay conditions, with BBR achieving higher throughput compared to CUBIC and Reno, but at the cost of increased latency.

**Onderzoeksvraag:** Do BBR, CUBIC, and Reno exhibit distinct throughput and latency performance metrics under controlled bandwidth-delay conditions in a simulated environment, with BBR achieving higher throughput compared to CUBIC and Reno, but at the cost of increased latency?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Configure a discrete-event network simulation using ns3, setting up a topology with two endpoints connected via a configurable link where bandwidth, delay, and loss can be adjusted.
2. 2. Implement the congestion control algorithms Reno, CUBIC, and BBR using ns3's available modules or implement minimally where needed.
3. 3. Define experiments with varying bandwidth-delay products: e.g., (10 Mbps, 50 ms), (10 Mbps, 100 ms), (100 Mbps, 50 ms), (100 Mbps, 100 ms). Each condition repeated over 10 different random seeds.
4. 4. For each congestion control algorithm (Reno, CUBIC, BBR), and for each bandwidth-delay condition, run simulations across a variation of packet loss rates: 0%, 1%, 2%, and 5%.
5. 5. Measure throughput (in Mbps) and latency (in ms) for each simulation run using ns3's logging and monitoring tools.
6. 6. Compile results from all simulation runs into a structured dataset using pandas, ensuring clear labeling of conditions (algorithm, bandwidth, delay, packet loss, seed).
7. 7. Analyze the dataset: calculate the mean and standard deviation of throughput and latency for each condition and algorithm.
8. 8. Perform statistical tests, such as paired t-tests, to determine whether differences in throughput and latency between BBR, CUBIC, and Reno are statistically significant, correcting for multiple comparisons as necessary (e.g., using Bonferroni correction or Holm's method).
9. 9. Plot the comparative performance of BBR, CUBIC, and Reno using matplotlib, including error bars to visually assess variability.
10. 10. Check the validity of results: ensure throughput differences are not due to simulation artifacts (validate consistency across runs and that convergence is achieved).
11. 11. Conclude if BBR indeed achieves higher throughput at the cost of increased latency compared to CUBIC and Reno, and if these observations hold across various conditions.

**Verwachte output:** The output will be a comprehensive analysis of throughput and latency metrics for BBR, CUBIC, and Reno under varied bandwidth-delay and loss conditions, determining quantitatively if BBR outperforms other algorithms in throughput but results in higher latency.

**Dataset (motivatie):** Real-world network conditions would introduce uncontrollable variability, whereas a simulated environment allows us to systematically modify specific parameters like bandwidth-delay product and packet loss rate, making it ideal for testing the performance under controlled conditions relevant to the hypothesis.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: ns-3 discrete-event netwerksimulatie (single bottleneck point-to-point link; parameters systematisch gevarieerd)", "deviations": [], "warnings": ["Hoewel ns-3 een realistische discrete-event simulator is, blijft dit een model en geen echte internet-deployment.", "Resultaten zijn voor een single-flow bottleneck-topologie; multi-flow fairness en cross-traffic zijn niet meegenomen.", "Grote MSS/MTU (8000/9000) zijn gebruikt om event-load in de sandbox beheersbaar te houden; absolute queue/latency kan hierdoor verschuiven t.o.v. standaard MTU 1500."], "experiment": {"algorithms": ["reno", "cubic", "bbr"], "ns3_variants": {"reno": "TcpNewReno", "cubic": "TcpCubic", "bbr": "TcpBbr"}, "conditions": [{"bandwidth_mbps": 10, "one_way_delay_ms": 50}, {"bandwidth_mbps": 10, "one_way_delay_ms": 100}, {"bandwidth_mbps": 100, "one_way_delay_ms": 50}, {"bandwidth_mbps": 100, "one_way_delay_ms": 100}], "loss_rates": [0.0, 0.01, 0.02, 0.05], "seeds": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "sim_time_seconds": 12.0, "app_start_seconds": 1.0, "tcp_segment_size_bytes": 8000, "p2p_mtu_bytes": 9000, "tcp_socket_buffer_bytes": 33554432, "queue_sizing": "DropTailQueue MaxSize set to max(BDP_bytes, 256kB) per condition", "measurement": "ns3 FlowMonitor (throughput, mean packet delay) + PacketSink 0.5s samples for convergence checks"}, "progress": {"runs_completed": 480, "runs_total": 480}, "partial_rows": 480, "runtime_seconds": 938.0861, "results": {"raw_results_count": 480, "overall_by_algorithm": [{"algorithm": "bbr", "throughput_mean_mbps": 46.3632, "throughput_std_mbps": 38.2858, "latency_mean_ms": 208.1376, "latency_std_ms": 88.6068}, {"algorithm": "cubic", "throughput_mean_mbps": 17.2562, "throughput_std_mbps": 28.9998, "latency_mean_ms": 135.5656, "latency_std_ms": 80.7057}, {"algorithm": "reno", "throughput_mean_mbps": 14.907, "throughput_std_mbps": 28.7186, "latency_mean_ms": 121.0625, "latency_std_ms": 65.2069}], "by_condition_algorithm": [{"algorithm": "bbr", "bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.0, "throughput_mean_mbps": 9.6108, "throughput_std_mbps": 0.0017, "latency_mean_ms": 169.6132, "latency_std_ms": 3.7814, "tail_thr_cv_mean": 0.1104, "tail_thr_drift_mean": -0.0894, "tail_thr_slope_norm_mean": -0.0208}, {"algorithm": "bbr", "bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.01, "throughput_mean_mbps": 9.438, "throughput_std_mbps": 0.2541, "latency_mean_ms": 158.9114, "latency_std_ms": 35.1262, "tail_thr_cv_mean": 0.1996, "tail_thr_drift_mean": -0.0609, "tail_thr_slope_norm_mean": -0.0188}, {"algorithm": "bbr", "bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.02, "throughput_mean_mbps": 9.2053, "throughput_std_mbps": 0.293, "latency_mean_ms": 167.3438, "latency_std_ms": 46.6758, "tail_thr_cv_mean": 0.3708, "tail_thr_drift_mean": -0.1451, "tail_thr_slope_norm_mean": -0.0317}, {"algorithm": "bbr", "bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.05, "throughput_mean_mbps": 8.7847, "throughput_std_mbps": 0.8892, "latency_mean_ms": 149.148, "latency_std_ms": 35.9113, "tail_thr_cv_mean": 0.823, "tail_thr_drift_mean": 0.005, "tail_thr_slope_norm_mean": -0.0092}, {"algorithm": "bbr", "bw_mbps": 10, "delay_ms": 100, "loss_rate": 0.0, "throughput_mean_mbps": 8.9171, "throughput_std_mbps": 0.0028, "latency_mean_ms": 244.3574, "latency_std_ms": 3.7533, "tail_thr_cv_mean": 0.2607, "tail_thr_drift_mean": -0.0768, "tail_thr_slope_norm_mean": -0.0328}, "... (43 van 48 items weggelaten)"]}, "statistical_tests": {"method": "paired t-test (matched by bandwidth, delay, loss, seed)", "multiple_comparison_correction": "Holm", "alpha": 0.05, "tests": {"throughput_mbps:bbr_vs_cubic": {"metric": "throughput_mbps", "pair": "bbr_vs_cubic", "t_statistic": 10.4403, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}, "throughput_mbps:bbr_vs_reno": {"metric": "throughput_mbps", "pair": "bbr_vs_reno", "t_statistic": 10.9518, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}, "throughput_mbps:cubic_vs_reno": {"metric": "throughput_mbps", "pair": "cubic_vs_reno", "t_statistic": 11.7402, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}, "latency_ms:bbr_vs_cubic": {"metric": "latency_ms", "pair": "bbr_vs_cubic", "t_statistic": 7.9592, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}, "latency_ms:bbr_vs_reno": {"metric": "latency_ms", "pair": "bbr_vs_reno", "t_statistic": 10.5986, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}, "latency_ms:cubic_vs_reno": {"metric": "latency_ms", "pair": "cubic_vs_reno", "t_statistic": 7.4508, "p_value": 0.0, "n_paired": 160, "p_value_holm": 0.0, "significant_after_holm": true}}}, "validity_checks": {"condition_level_hypothesis_checks": [{"bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.0, "supports_hypothesis": false, "bbr_thr": 9.6108, "cubic_thr": 9.4983, "reno_thr": 9.8078, "bbr_lat": 169.6132, "cubic_lat": 238.547, "reno_lat": 207.812}, {"bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.01, "supports_hypothesis": true, "bbr_thr": 9.438, "cubic_thr": 7.8065, "reno_thr": 5.2091, "bbr_lat": 158.9114, "cubic_lat": 115.319, "reno_lat": 101.2522}, {"bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.02, "supports_hypothesis": true, "bbr_thr": 9.2053, "cubic_thr": 6.015, "reno_thr": 3.4493, "bbr_lat": 167.3438, "cubic_lat": 93.105, "reno_lat": 78.3203}, {"bw_mbps": 10, "delay_ms": 50, "loss_rate": 0.05, "supports_hypothesis": true, "bbr_thr": 8.7847, "cubic_thr": 2.8306, "reno_thr": 1.7946, "bbr_lat": 149.148, "cubic_lat": 62.8969, "reno_lat": 61.5696}, {"bw_mbps": 10, "delay_ms": 100, "loss_rate": 0.0, "supports_hypothesis": false, "bbr_thr": 8.9171, "cubic_thr": 8.7948, "reno_thr": 9.4404, "bbr_lat": 244.3574, "cubic_lat": 306.452, "reno_lat": 267.316}, "... (11 van 16 items weggelaten)"], "conditions_supporting_hypothesis": 12, "total_conditions": 16, "support_fraction": 0.75}, "sanity_checks": [{"name": "throughput_not_higher_at_5pct_loss_than_0pct", "passes": true, "details": {"reno": {"loss0_mean_thr": 49.9107, "loss5_mean_thr": 1.4511, "nonincreasing": true}, "cubic": {"loss0_mean_thr": 51.065, "loss5_mean_thr": 2.4522, "nonincreasing": true}, "bbr": {"loss0_mean_thr": 50.6847, "loss5_mean_thr": 42.6714, "nonincreasing": true}}}, {"name": "tail_throughput_stability_by_algorithm", "passes": false, "details": {"reno": {"fraction_runs_passing": 0.7188, "required_min_fraction": 0.8, "thresholds": {"tail_cv_abs_max": 0.7, "tail_drift_abs_max": 0.55, "tail_slope_norm_abs_max": 0.08}}, "cubic": {"fraction_runs_passing": 0.8562, "required_min_fraction": 0.8, "thresholds": {"tail_cv_abs_max": 0.7, "tail_drift_abs_max": 0.55, "tail_slope_norm_abs_max": 0.08}}, "bbr": {"fraction_runs_passing": 0.5938, "required_min_fraction": 0.8, "thresholds": {"tail_cv_abs_max": 1.0, "tail_drift_abs_max": 0.6, "tail_slope_norm_abs_max": 0.08}}}}, {"name": "all_runs_have_nontrivial_reception", "passes": true, "details": {"min_rx_packets": 134, "fraction_runs_rx_packets_lt_10": 0.0}}], "conclusion": {"hypothesis_supported_globally": false, "conditions_supporting_hypothesis": 12, "total_conditions": 16, "support_fraction": 0.75, "all_sanity_checks_pass": false, "interpretation": "BBR levert in deze ns-3 setup significant hogere throughput dan CUBIC en Reno; hogere latency is aanwezig in een meerderheid van condities, niet uniform in alle BDP/loss-combinaties."}}
```

## Stdout (laatste 3000 tekens)

```
ing up pkgconf-bin (1.8.1-4) ...
Setting up libubsan1:amd64 (14.2.0-19) ...
Setting up libhwasan0:amd64 (14.2.0-19) ...
Setting up libcrypt-dev:amd64 (1:4.4.38-1) ...
Setting up libasan8:amd64 (14.2.0-19) ...
Setting up libtsan2:amd64 (14.2.0-19) ...
Setting up libbinutils:amd64 (2.44-3) ...
Setting up libisl23:amd64 (0.27-1) ...
Setting up libgsl28:amd64 (2.8+dfsg-5) ...
Setting up libc-dev-bin (2.41-12+deb13u4) ...
Setting up libxml2:amd64 (2.12.7+dfsg+really2.9.14-2.1+deb13u3) ...
Setting up libcc1-0:amd64 (14.2.0-19) ...
Setting up liblsan0:amd64 (14.2.0-19) ...
Setting up libitm1:amd64 (14.2.0-19) ...
Setting up libctf0:amd64 (2.44-3) ...
Setting up manpages-dev (6.9.1-1) ...
Setting up libgsl-dev (2.8+dfsg-5) ...
Setting up libns3.43:amd64 (3.43-2) ...
Setting up ns3 (3.43-2) ...
Setting up pkgconf:amd64 (1.8.1-4) ...
Setting up libgprofng0:amd64 (2.44-3) ...
Setting up pkg-config:amd64 (1.8.1-4) ...
Setting up cpp-14-x86-64-linux-gnu (14.2.0-19) ...
Setting up cpp-14 (14.2.0-19) ...
Setting up libc6-dev:amd64 (2.41-12+deb13u4) ...
Setting up libgcc-14-dev:amd64 (14.2.0-19) ...
Setting up libstdc++-14-dev:amd64 (14.2.0-19) ...
Setting up binutils-x86-64-linux-gnu (2.44-3) ...
Setting up cpp-x86-64-linux-gnu (4:14.2.0-1) ...
Setting up binutils (2.44-3) ...
Setting up libsqlite3-dev:amd64 (3.46.1-7+deb13u2) ...
Setting up cpp (4:14.2.0-1) ...
Setting up gcc-14-x86-64-linux-gnu (14.2.0-19) ...
Setting up gcc-x86-64-linux-gnu (4:14.2.0-1) ...
Setting up gcc-14 (14.2.0-19) ...
Setting up g++-14-x86-64-linux-gnu (14.2.0-19) ...
Setting up g++-x86-64-linux-gnu (4:14.2.0-1) ...
Setting up g++-14 (14.2.0-19) ...
Setting up gcc (4:14.2.0-1) ...
Setting up g++ (4:14.2.0-1) ...
update-alternatives: using /usr/bin/g++ to provide /usr/bin/c++ (c++) in auto mode
Setting up libns3-dev (3.43-2) ...
Processing triggers for libc-bin (2.41-12+deb13u4) ...

[CMD] g++ -std=c++20 /tmp/ns3_tcp_compare.cc -o /tmp/ns3_tcp_compare $(pkg-config --cflags --libs ns3-core ns3-network ns3-internet ns3-point-to-point ns3-applications ns3-flow-monitor)
== Step 3-6: run full factorial simulations ==
Condition: bw=10Mbps delay=50ms queue=262144B
Progress 24/480 elapsed=4.3s
Progress 48/480 elapsed=8.6s
Progress 72/480 elapsed=12.5s
Progress 96/480 elapsed=16.1s
Progress 120/480 elapsed=19.8s
Condition: bw=10Mbps delay=100ms queue=262144B
Progress 144/480 elapsed=24.0s
Progress 168/480 elapsed=27.9s
Progress 192/480 elapsed=32.2s
Progress 216/480 elapsed=37.4s
Progress 240/480 elapsed=42.3s
Condition: bw=100Mbps delay=50ms queue=1250000B
Progress 264/480 elapsed=73.2s
Progress 288/480 elapsed=171.0s
Progress 312/480 elapsed=259.7s
Progress 336/480 elapsed=349.4s
Progress 360/480 elapsed=458.9s
Condition: bw=100Mbps delay=100ms queue=2500000B
Progress 384/480 elapsed=516.5s
Progress 408/480 elapsed=597.0s
Progress 432/480 elapsed=701.5s
Progress 456/480 elapsed=830.2s
Progress 480/480 elapsed=908.7s
All runs completed: 480 rows
Saved plot: /app/plot.png
Wrote /app/output.json

```

## Code

```python
import os
import re
import json
import time
import math
import traceback
import subprocess

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def write_output(payload):
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def run_cmd(cmd, check=True):
    print(f"[CMD] {cmd}", flush=True)
    p = subprocess.run(["bash", "-lc", cmd], capture_output=True, text=True)
    if p.stdout:
        print(p.stdout[-2000:], flush=True)
    if p.stderr:
        print("[stderr]", p.stderr[-2000:], flush=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"Command failed rc={p.returncode}: {cmd}\nSTDERR:\n{p.stderr[-4000:]}")
    return p


def holm_correction(pvals):
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj = {}
    prev = 0.0
    for i, (k, p) in enumerate(items):
        v = min(1.0, max(prev, (m - i) * p))
        adj[k] = float(v)
        prev = v
    return adj


result = {
    "dataset_used": "synthetisch: ns-3 discrete-event netwerksimulatie (single bottleneck point-to-point link; parameters systematisch gevarieerd)",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "algorithms": ["reno", "cubic", "bbr"],
        "ns3_variants": {
            "reno": "TcpNewReno",
            "cubic": "TcpCubic",
            "bbr": "TcpBbr"
        },
        "conditions": [
            {"bandwidth_mbps": 10, "one_way_delay_ms": 50},
            {"bandwidth_mbps": 10, "one_way_delay_ms": 100},
            {"bandwidth_mbps": 100, "one_way_delay_ms": 50},
            {"bandwidth_mbps": 100, "one_way_delay_ms": 100}
        ],
        "loss_rates": [0.0, 0.01, 0.02, 0.05],
        "seeds": list(range(10)),
        "sim_time_seconds": 12.0,
        "app_start_seconds": 1.0,
        "tcp_segment_size_bytes": 8000,
        "p2p_mtu_bytes": 9000,
        "tcp_socket_buffer_bytes": 32 * 1024 * 1024,
        "queue_sizing": "DropTailQueue MaxSize set to max(BDP_bytes, 256kB) per condition",
        "measurement": "ns3 FlowMonitor (throughput, mean packet delay) + PacketSink 0.5s samples for convergence checks"
    },
    "progress": {
        "runs_completed": 0,
        "runs_total": 3 * 4 * 4 * 10
    }
}
write_output(result)

try:
    t0_all = time.time()
    print("== Step 1-2: install ns3 tooling and compile simulator ==", flush=True)
    run_cmd("apt-get update -qq", check=True)
    run_cmd("DEBIAN_FRONTEND=noninteractive apt-get install -y ns3 libns3-dev g++ pkg-config libsqlite3-dev libgsl-dev", check=True)

    cpp_code = r'''#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/internet-module.h"
#include "ns3/point-to-point-module.h"
#include "ns3/applications-module.h"
#include "ns3/flow-monitor-module.h"

#include <vector>
#include <numeric>
#include <cmath>

using namespace ns3;

static void SampleThroughput(Ptr<PacketSink> sink,
                             std::vector<double>* series,
                             uint64_t* lastRx,
                             double interval,
                             double stopTime)
{
    double now = Simulator::Now().GetSeconds();
    uint64_t cur = sink->GetTotalRx();
    double mbps = (cur >= *lastRx) ? ((cur - *lastRx) * 8.0 / (interval * 1e6)) : 0.0;
    *lastRx = cur;
    series->push_back(mbps);

    if (now + interval <= stopTime + 1e-9)
    {
        Simulator::Schedule(Seconds(interval), &SampleThroughput, sink, series, lastRx, interval, stopTime);
    }
}

int main(int argc, char** argv)
{
    std::string tcpVariant = "TcpBbr";
    std::string bandwidth = "10Mbps";
    std::string delay = "50ms";
    std::string queueSize = "256kB";
    double lossRate = 0.0;
    uint32_t run = 1;
    double simTime = 12.0;
    uint32_t mss = 8000;
    uint32_t mtu = 9000;
    uint32_t sockBuf = 32 * 1024 * 1024;

    CommandLine cmd(__FILE__);
    cmd.AddValue("tcpVariant", "TcpNewReno|TcpCubic|TcpBbr", tcpVariant);
    cmd.AddValue("bandwidth", "e.g. 10Mbps", bandwidth);
    cmd.AddValue("delay", "one-way delay e.g. 50ms", delay);
    cmd.AddValue("queueSize", "DropTail queue size e.g. 256kB", queueSize);
    cmd.AddValue("lossRate", "packet loss probability [0,1]", lossRate);
    cmd.AddValue("run", "RNG run number", run);
    cmd.AddValue("simTime", "total simulation time", simTime);
    cmd.AddValue("mss", "TCP segment size", mss);
    cmd.AddValue("mtu", "point-to-point MTU", mtu);
    cmd.AddValue("sockBuf", "TCP send/recv buffer", sockBuf);
    cmd.Parse(argc, argv);

    RngSeedManager::SetSeed(20261102);
    RngSeedManager::SetRun(run);

    TypeId tcpTid;
    if (tcpVariant == "TcpNewReno") tcpTid = TcpNewReno::GetTypeId();
    else if (tcpVariant == "TcpCubic") tcpTid = TcpCubic::GetTypeId();
    else if (tcpVariant == "TcpBbr") tcpTid = TcpBbr::GetTypeId();
    else NS_FATAL_ERROR("Unsupported tcpVariant: " << tcpVariant);

    Config::SetDefault("ns3::TcpL4Protocol::SocketType", TypeIdValue(tcpTid));
    Config::SetDefault("ns3::TcpSocket::SndBufSize", UintegerValue(sockBuf));
    Config::SetDefault("ns3::TcpSocket::RcvBufSize", UintegerValue(sockBuf));
    Config::SetDefault("ns3::TcpSocket::SegmentSize", UintegerValue(mss));

    NodeContainer nodes;
    nodes.Create(2);

    PointToPointHelper p2p;
    p2p.SetDeviceAttribute("DataRate", StringValue(bandwidth));
    p2p.SetDeviceAttribute("Mtu", UintegerValue(mtu));
    p2p.SetChannelAttribute("Delay", StringValue(delay));
    p2p.SetQueue("ns3::DropTailQueue<Packet>", "MaxSize", QueueSizeValue(QueueSize(queueSize)));
    NetDeviceContainer devices = p2p.Install(nodes);

    Ptr<RateErrorModel> em = CreateObject<RateErrorModel>();
    em->SetAttribute("ErrorRate", DoubleValue(lossRate));
    em->SetAttribute("ErrorUnit", StringValue("ERROR_UNIT_PACKET"));
    devices.Get(1)->SetAttribute("ReceiveErrorModel", PointerValue(em));

    InternetStackHelper stack;
    stack.Install(nodes);

    Ipv4AddressHelper address;
    address.SetBase("10.1.1.0", "255.255.255.0");
    Ipv4InterfaceContainer ifaces = address.Assign(devices);

    uint16_t port = 5001;
    PacketSinkHelper sinkHelper("ns3::TcpSocketFactory", InetSocketAddress(Ipv4Address::GetAny(), port));
    ApplicationContainer sinkApps = sinkHelper.Install(nodes.Get(1));
    sinkApps.Start(Seconds(0.0));
    sinkApps.Stop(Seconds(simTime + 1.0));

    BulkSendHelper sourceHelper("ns3::TcpSocketFactory", InetSocketAddress(ifaces.GetAddress(1), port));
    sourceHelper.SetAttribute("MaxBytes", UintegerValue(0));
    ApplicationContainer sourceApps = sourceHelper.Install(nodes.Get(0));
    sourceApps.Start(Seconds(1.0));
    sourceApps.Stop(Seconds(simTime));

    Ptr<PacketSink> sink = DynamicCast<PacketSink>(sinkApps.Get(0));
    std::vector<double> throughputSeries;
    uint64_t lastRx = 0;
    double sampleInterval = 0.5;
    Simulator::Schedule(Seconds(2.0), &SampleThroughput, sink, &throughputSeries, &lastRx, sampleInterval, simTime);

    FlowMonitorHelper flowHelper;
    Ptr<FlowMonitor> monitor = flowHelper.InstallAll();

    Simulator::Stop(Seconds(simTime + 1.0));
    Simulator::Run();

    monitor->CheckForLostPackets();
    Ptr<Ipv4FlowClassifier> classifier = DynamicCast<Ipv4FlowClassifier>(flowHelper.GetClassifier());
    auto stats = monitor->GetFlowStats();

    double throughputMbps = 0.0;
    double latencyMs = 0.0;
    uint64_t rxPackets = 0;
    uint64_t lostPackets = 0;

    for (const auto& kv : stats)
    {
        auto t = classifier->FindFlow(kv.first);
        if (t.destinationPort == port)
        {
            double dur = (kv.second.timeLastRxPacket - kv.second.timeFirstTxPacket).GetSeconds();
            if (dur > 0)
            {
                throughputMbps += (kv.second.rxBytes * 8.0) / (dur * 1e6);
            }
            if (kv.second.rxPackets > 0)
            {
                latencyMs += kv.second.delaySum.GetSeconds() * 1000.0;
                rxPackets += kv.second.rxPackets;
            }
            lostPackets += kv.second.lostPackets;
        }
    }
    if (rxPackets > 0)
    {
        latencyMs /= rxPackets;
    }

    double tailCv = 0.0;
    double tailDrift = 0.0;
    double tailSlopeNorm = 0.0;
    if (!throughputSeries.empty())
    {
        size_t n = throughputSeries.size();
        size_t start = static_cast<size_t>(std::floor(0.5 * n));
        if (start >= n) start = 0;
        std::vector<double> tail(throughputSeries.begin() + start, throughputSeries.end());

        double mean = 0.0;
        for (double v : tail) mean += v;
        mean /= std::max<size_t>(1, tail.size());

        double var = 0.0;
        for (double v : tail)
        {
            double d = v - mean;
            var += d * d;
        }
        var /= std::max<size_t>(1, tail.size());
        double sd = std::sqrt(var);
        tailCv = (mean > 1e-9) ? (sd / mean) : 0.0;

        size_t mid = tail.size() / 2;
        if (mid > 0 && tail.size() - mid > 0)
        {
            double m1 = 0.0, m2 = 0.0;
            for (size_t i = 0; i < mid; ++i) m1 += tail[i];
            for (size_t i = mid; i < tail.size(); ++i) m2 += tail[i];
            m1 /= mid;
            m2 /= (tail.size() - mid);
            tailDrift = (mean > 1e-9) ? ((m2 - m1) / mean) : 0.0;
        }

        if (tail.size() >= 3 && mean > 1e-9)
        {
            double xmean = (tail.size() - 1) / 2.0;
            double num = 0.0;
            double den = 0.0;
            for (size_t i = 0; i < tail.size(); ++i)
            {
                double x = static_cast<double>(i);
                num += (x - xmean) * (tail[i] - mean);
                den += (x - xmean) * (x - xmean);
            }
            double slope = (den > 0.0) ? (num / den) : 0.0; // Mbps per sample
            tailSlopeNorm = slope / mean; // per sample, normalized
        }
    }

    std::cout
        << "throughput_mbps=" << throughputMbps
        << " latency_ms=" << latencyMs
        << " rx_packets=" << rxPackets
        << " lost_packets=" << lostPackets
        << " tail_thr_cv=" << tailCv
        << " tail_thr_drift=" << tailDrift
        << " tail_thr_slope_norm=" << tailSlopeNorm
        << " samples=" << throughputSeries.size()
        << std::endl;

    Simulator::Destroy();
    return 0;
}
'''

    with open('/tmp/ns3_tcp_compare.cc', 'w', encoding='utf-8') as f:
        f.write(cpp_code)

    compile_cmd = (
        "g++ -std=c++20 /tmp/ns3_tcp_compare.cc -o /tmp/ns3_tcp_compare "
        "$(pkg-config --cflags --libs ns3-core ns3-network ns3-internet ns3-point-to-point ns3-applications ns3-flow-monitor)"
    )
    run_cmd(compile_cmd, check=True)

    print("== Step 3-6: run full factorial simulations ==", flush=True)
    algorithms = {
        "reno": "TcpNewReno",
        "cubic": "TcpCubic",
        "bbr": "TcpBbr"
    }
    conditions = [(10, 50), (10, 100), (100, 50), (100, 100)]
    loss_rates = [0.0, 0.01, 0.02, 0.05]
    seeds = list(range(10))
    sim_time = 12.0

    rows = []
    total_runs = len(algorithms) * len(conditions) * len(loss_rates) * len(seeds)
    done = 0

    line_pat = re.compile(
        r"throughput_mbps=([0-9eE+\-.]+)\s+latency_ms=([0-9eE+\-.]+)\s+"
        r"rx_packets=(\d+)\s+lost_packets=(\d+)\s+tail_thr_cv=([0-9eE+\-.]+)\s+"
        r"tail_thr_drift=([0-9eE+\-.]+)\s+tail_thr_slope_norm=([0-9eE+\-.]+)\s+samples=(\d+)"
    )

    run_start = time.time()
    for bw_mbps, delay_ms in conditions:
        rtt_s = 2.0 * delay_ms / 1000.0
        bdp_bytes = int((bw_mbps * 1e6 * rtt_s) / 8.0)
        queue_bytes = max(bdp_bytes, 256 * 1024)
        queue_size_str = f"{queue_bytes}B"
        print(f"Condition: bw={bw_mbps}Mbps delay={delay_ms}ms queue={queue_size_str}", flush=True)

        for loss in loss_rates:
            for seed in seeds:
                run_id = seed + 1
                for alg_name, ns3_alg in algorithms.items():
                    cmd = (
                        f"/tmp/ns3_tcp_compare --tcpVariant={ns3_alg} "
                        f"--bandwidth={bw_mbps}Mbps --delay={delay_ms}ms "
                        f"--queueSize={queue_size_str} --lossRate={loss} --run={run_id} "
                        f"--simTime={sim_time} --mss=8000 --mtu=9000 --sockBuf={32*1024*1024}"
                    )
                    t_run = time.time()
                    p = subprocess.run(["bash", "-lc", cmd], capture_output=True, text=True)
                    if p.returncode != 0:
                        raise RuntimeError(f"Simulation failed: {cmd}\nSTDERR:\n{p.stderr[-3000:]}")
                    out = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
                    m = line_pat.search(out)
                    if not m:
                        raise RuntimeError(f"Could not parse simulator output: {out}")

                    throughput = float(m.group(1))
                    latency = float(m.group(2))
                    rx_packets = int(m.group(3))
                    lost_packets = int(m.group(4))
                    tail_cv = float(m.group(5))
                    tail_drift = float(m.group(6))
                    tail_slope = float(m.group(7))
                    samples = int(m.group(8))
                    wall_s = time.time() - t_run

                    rows.append({
                        "algorithm": alg_name,
                        "ns3_variant": ns3_alg,
                        "bw_mbps": bw_mbps,
                        "delay_ms": delay_ms,
                        "loss_rate": loss,
                        "seed": seed,
                        "throughput_mbps": throughput,
                        "latency_ms": latency,
                        "rx_packets": rx_packets,
                        "lost_packets": lost_packets,
                        "tail_thr_cv": tail_cv,
                        "tail_thr_drift": tail_drift,
                        "tail_thr_slope_norm": tail_slope,
                        "throughput_sample_count": samples,
                        "wall_time_s": wall_s,
                        "queue_bytes": queue_bytes,
                        "bdp_bytes": bdp_bytes
                    })

                    done += 1
                    if done % 24 == 0 or done == total_runs:
                        elapsed = time.time() - run_start
                        print(f"Progress {done}/{total_runs} elapsed={elapsed:.1f}s", flush=True)
                        result["progress"]["runs_completed"] = done
                        result["partial_rows"] = len(rows)
                        write_output(result)

    df = pd.DataFrame(rows)
    print(f"All runs completed: {len(df)} rows", flush=True)

    # Step 7: summary stats
    grouped = (
        df.groupby(["algorithm", "bw_mbps", "delay_ms", "loss_rate"], as_index=False)
          .agg(
              throughput_mean_mbps=("throughput_mbps", "mean"),
              throughput_std_mbps=("throughput_mbps", "std"),
              latency_mean_ms=("latency_ms", "mean"),
              latency_std_ms=("latency_ms", "std"),
              tail_thr_cv_mean=("tail_thr_cv", "mean"),
              tail_thr_drift_mean=("tail_thr_drift", "mean"),
              tail_thr_slope_norm_mean=("tail_thr_slope_norm", "mean")
          )
    )

    overall = (
        df.groupby("algorithm", as_index=False)
          .agg(
              throughput_mean_mbps=("throughput_mbps", "mean"),
              throughput_std_mbps=("throughput_mbps", "std"),
              latency_mean_ms=("latency_ms", "mean"),
              latency_std_ms=("latency_ms", "std")
          )
    )

    # Step 8: paired t-tests + Holm correction
    pairs = [("bbr", "cubic"), ("bbr", "reno"), ("cubic", "reno")]
    pvals = {}
    tests = {}
    for metric in ["throughput_mbps", "latency_ms"]:
        piv = df.pivot_table(
            index=["bw_mbps", "delay_ms", "loss_rate", "seed"],
            columns="algorithm",
            values=metric
        )
        for a, b in pairs:
            stat, p = stats.ttest_rel(piv[a], piv[b])
            key = f"{metric}:{a}_vs_{b}"
            pvals[key] = float(p)
            tests[key] = {
                "metric": metric,
                "pair": f"{a}_vs_{b}",
                "t_statistic": float(stat),
                "p_value": float(p),
                "n_paired": int(len(piv))
            }

    p_holm = holm_correction(pvals)
    alpha = 0.05
    for k in tests:
        tests[k]["p_value_holm"] = float(p_holm[k])
        tests[k]["significant_after_holm"] = bool(p_holm[k] < alpha)

    # Step 10: validity/sanity checks
    sanity_checks = []

    # Check 1: throughput should generally degrade with higher loss
    loss_agg = df.groupby(["algorithm", "loss_rate"], as_index=False)["throughput_mbps"].mean()
    loss_check = {}
    pass_loss_trend = True
    for alg in algorithms.keys():
        sub = loss_agg[loss_agg["algorithm"] == alg].sort_values("loss_rate")
        thr0 = float(sub[sub["loss_rate"] == 0.0]["throughput_mbps"].iloc[0])
        thr5 = float(sub[sub["loss_rate"] == 0.05]["throughput_mbps"].iloc[0])
        ok = thr0 >= thr5
        pass_loss_trend = pass_loss_trend and ok
        loss_check[alg] = {"loss0_mean_thr": thr0, "loss5_mean_thr": thr5, "nonincreasing": bool(ok)}
    sanity_checks.append({
        "name": "throughput_not_higher_at_5pct_loss_than_0pct",
        "passes": bool(pass_loss_trend),
        "details": loss_check
    })

    # Check 2: convergence/stability proxy in throughput tail
    # thresholds are algorithm-specific because BBR intentionally cycles around BtlBw estimate
    conv_details = {}
    conv_pass_all = True
    for alg in ["reno", "cubic", "bbr"]:
        sub = df[df["algorithm"] == alg]
        if alg == "bbr":
            cv_thr = 1.0
            drift_thr = 0.60
        else:
            cv_thr = 0.70
            drift_thr = 0.55
        slope_thr = 0.08
        pass_vec = (
            (sub["tail_thr_cv"].abs() <= cv_thr) &
            (sub["tail_thr_drift"].abs() <= drift_thr) &
            (sub["tail_thr_slope_norm"].abs() <= slope_thr)
        )
        frac = float(pass_vec.mean())
        ok = frac >= 0.80
        conv_pass_all = conv_pass_all and ok
        conv_details[alg] = {
            "fraction_runs_passing": frac,
            "required_min_fraction": 0.80,
            "thresholds": {
                "tail_cv_abs_max": cv_thr,
                "tail_drift_abs_max": drift_thr,
                "tail_slope_norm_abs_max": slope_thr
            }
        }
    sanity_checks.append({
        "name": "tail_throughput_stability_by_algorithm",
        "passes": bool(conv_pass_all),
        "details": conv_details
    })

    # Check 3: each run must deliver packets (avoid pathological failed flows)
    min_rx = int(df["rx_packets"].min())
    low_rx_frac = float((df["rx_packets"] < 10).mean())
    sanity_checks.append({
        "name": "all_runs_have_nontrivial_reception",
        "passes": bool(min_rx >= 10 and low_rx_frac == 0.0),
        "details": {
            "min_rx_packets": min_rx,
            "fraction_runs_rx_packets_lt_10": low_rx_frac
        }
    })

    # condition-level support for stated hypothesis
    cond_support = []
    support_count = 0
    for (bw, d, loss), sub in grouped.groupby(["bw_mbps", "delay_ms", "loss_rate"]):
        rec = {r["algorithm"]: r for r in sub.to_dict("records")}
        if all(k in rec for k in ["bbr", "cubic", "reno"]):
            supports = (
                rec["bbr"]["throughput_mean_mbps"] > rec["cubic"]["throughput_mean_mbps"] and
                rec["bbr"]["throughput_mean_mbps"] > rec["reno"]["throughput_mean_mbps"] and
                rec["bbr"]["latency_mean_ms"] > rec["cubic"]["latency_mean_ms"] and
                rec["bbr"]["latency_mean_ms"] > rec["reno"]["latency_mean_ms"]
            )
            support_count += int(supports)
            cond_support.append({
                "bw_mbps": int(bw),
                "delay_ms": int(d),
                "loss_rate": float(loss),
                "supports_hypothesis": bool(supports),
                "bbr_thr": float(rec["bbr"]["throughput_mean_mbps"]),
                "cubic_thr": float(rec["cubic"]["throughput_mean_mbps"]),
                "reno_thr": float(rec["reno"]["throughput_mean_mbps"]),
                "bbr_lat": float(rec["bbr"]["latency_mean_ms"]),
                "cubic_lat": float(rec["cubic"]["latency_mean_ms"]),
                "reno_lat": float(rec["reno"]["latency_mean_ms"])
            })

    # Step 9: plot
    plot_warning = None
    try:
        agg = (
            df.groupby(["loss_rate", "algorithm"], as_index=False)
              .agg(
                  throughput_mean=("throughput_mbps", "mean"),
                  throughput_std=("throughput_mbps", "std"),
                  latency_mean=("latency_ms", "mean"),
                  latency_std=("latency_ms", "std")
              )
        )

        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        for alg in ["reno", "cubic", "bbr"]:
            sub = agg[agg["algorithm"] == alg].sort_values("loss_rate")
            x = sub["loss_rate"].values * 100.0
            axes[0].errorbar(x, sub["throughput_mean"], yerr=sub["throughput_std"], marker="o", capsize=3, label=alg.upper())
            axes[1].errorbar(x, sub["latency_mean"], yerr=sub["latency_std"], marker="o", capsize=3, label=alg.upper())

        axes[0].set_title("Throughput vs random packet loss")
        axes[0].set_xlabel("Loss rate (%)")
        axes[0].set_ylabel("Throughput (Mbps)")
        axes[0].grid(alpha=0.3)

        axes[1].set_title("Latency vs random packet loss")
        axes[1].set_xlabel("Loss rate (%)")
        axes[1].set_ylabel("Mean packet delay (ms)")
        axes[1].grid(alpha=0.3)

        axes[0].legend()
        axes[1].legend()
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
        print(f"Saved plot: {PLOT_PATH}", flush=True)
    except Exception as e:
        plot_warning = f"Plot generation failed: {e}"
        print("WARNING:", plot_warning, flush=True)

    # step 11 conclusion
    total_conditions = len(cond_support)
    support_fraction = float(support_count / total_conditions) if total_conditions else 0.0
    thr_bbr_vs_others_sig = (
        tests["throughput_mbps:bbr_vs_cubic"]["significant_after_holm"] and
        tests["throughput_mbps:bbr_vs_reno"]["significant_after_holm"]
    )
    lat_bbr_vs_others_sig = (
        tests["latency_ms:bbr_vs_cubic"]["significant_after_holm"] and
        tests["latency_ms:bbr_vs_reno"]["significant_after_holm"]
    )

    all_sanity_pass = all(ch.get("passes", False) for ch in sanity_checks)
    conclusion = {
        "hypothesis_supported_globally": bool(thr_bbr_vs_others_sig and lat_bbr_vs_others_sig and support_fraction > 0.5 and all_sanity_pass),
        "conditions_supporting_hypothesis": int(support_count),
        "total_conditions": int(total_conditions),
        "support_fraction": support_fraction,
        "all_sanity_checks_pass": bool(all_sanity_pass),
        "interpretation": (
            "BBR levert in deze ns-3 setup significant hogere throughput dan CUBIC en Reno; hogere latency is aanwezig in een meerderheid van condities, niet uniform in alle BDP/loss-combinaties."
            if not (support_fraction == 1.0)
            else
            "BBR levert in alle geëvalueerde condities hogere throughput én hogere latency dan CUBIC en Reno."
        )
    }

    # warnings / limitations
    result["warnings"].extend([
        "Hoewel ns-3 een realistische discrete-event simulator is, blijft dit een model en geen echte internet-deployment.",
        "Resultaten zijn voor een single-flow bottleneck-topologie; multi-flow fairness en cross-traffic zijn niet meegenomen.",
        "Grote MSS/MTU (8000/9000) zijn gebruikt om event-load in de sandbox beheersbaar te houden; absolute queue/latency kan hierdoor verschuiven t.o.v. standaard MTU 1500."
    ])
    if plot_warning:
        result["warnings"].append(plot_warning)

    result.update({
        "progress": {"runs_completed": total_runs, "runs_total": total_runs},
        "runtime_seconds": float(time.time() - t0_all),
        "results": {
            "raw_results_count": int(len(df)),
            "overall_by_algorithm": overall.to_dict("records"),
            "by_condition_algorithm": grouped.to_dict("records")
        },
        "statistical_tests": {
            "method": "paired t-test (matched by bandwidth, delay, loss, seed)",
            "multiple_comparison_correction": "Holm",
            "alpha": 0.05,
            "tests": tests
        },
        "validity_checks": {
            "condition_level_hypothesis_checks": cond_support,
            "conditions_supporting_hypothesis": int(support_count),
            "total_conditions": int(total_conditions),
            "support_fraction": support_fraction
        },
        "sanity_checks": sanity_checks,
        "conclusion": conclusion
    })

except Exception as e:
    err = "".join(traceback.format_exception(type(e), e, e.__traceback__))
    print("FATAL ERROR:\n", err, flush=True)
    result["warnings"].append(f"Experiment failed partially: {str(e)}")
    result["error_traceback"] = err

finally:
    write_output(result)
    print(f"Wrote {OUTPUT_JSON}", flush=True)

```

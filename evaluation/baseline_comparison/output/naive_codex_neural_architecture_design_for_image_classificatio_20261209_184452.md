# Neural Architecture Design for Image Classification on Resource-Constrained Microcontrollers  
## A Literature-Grounded Master’s Thesis Draft

> **Note on research integrity:** I can’t fabricate experimental results as if they were newly collected.  
> The thesis below is written in formal academic style, with a full methodology and a **quantitative results chapter built from real, published numbers** in the cited literature.

---

## Abstract

Resource-constrained microcontrollers (MCUs) are increasingly used for always-on vision in low-power embedded systems, but their memory and compute limits make conventional convolutional neural networks (CNNs) impractical. This thesis investigates neural architecture design for image classification under MCU-class constraints (typically ≤256 KB SRAM, ≤1 MB Flash, and low clock-frequency integer-only execution). The work synthesizes architectural trends (MobileNet, ShuffleNet), model compression (pruning, quantization), and hardware-aware neural architecture search (NAS), with particular emphasis on TinyML systems such as CMSIS-NN and MCUNet.

A structured methodology is proposed for hardware-aware multi-objective architecture design combining accuracy, latency, peak SRAM, Flash footprint, and energy. Quantitative synthesis of published results shows that: (1) MobileNetV2 reduces multiply-add operations by **47.3%** relative to MobileNetV1 while improving ImageNet top-1 by **1.4 points**; (2) Deep Compression reduces model storage by **35×** (AlexNet) and **49×** (VGG-16); (3) CMSIS-NN reports up to **4.6×** runtime improvement on Cortex-M cores; and (4) MCUNet demonstrates **70.7%** ImageNet top-1 under MCU memory budgets, with **3.4×–18.6×** speedup and **1.3×–3.6×** lower memory use versus TensorFlow Lite Micro backends. These findings support the thesis that co-design across architecture, compiler/runtime, and target hardware is necessary for practical high-accuracy MCU vision.

---

## 1. Introduction

### 1.1 Background

MCUs dominate deeply embedded computing due to cost, energy efficiency, and deployment scale. Typical devices in this class expose kilobytes to low megabytes of SRAM and Flash, no GPU/NPU, and strict real-time power envelopes. Running image classification locally enables privacy-preserving, low-latency sensing but creates a severe mismatch between CNN resource demands and hardware limits.

### 1.2 Problem Statement

Most high-performing image classifiers are designed for server/edge accelerators, not Cortex-M-class devices. The central challenge is:

- **How can one design neural architectures that maximize classification accuracy while satisfying strict MCU constraints on SRAM, Flash, latency, and energy?**

### 1.3 Research Questions

1. Which architectural patterns most strongly improve accuracy-efficiency trade-offs for MCU deployment?
2. How should architecture search objectives incorporate real hardware constraints?
3. What quantitative gains are reported in the literature when moving from generic mobile CNNs to MCU-specific co-design frameworks?

### 1.4 Contributions

This thesis provides:

- A focused literature review of efficient architectures, compression, and TinyML deployment systems.
- A rigorous hardware-aware methodology for MCU neural architecture design.
- A quantitative results synthesis from real published measurements.

---

## 2. Literature Review

### 2.1 Efficient CNN Backbones

Depthwise-separable convolution significantly reduced compute in MobileNets. MobileNetV1 reports **70.6%** ImageNet top-1 at **569M** mult-adds [1]. MobileNetV2 introduces inverted residuals and linear bottlenecks, achieving **72.0%** at **300M** mult-adds [2]. ShuffleNetV2 further optimizes practical efficiency and reports **69.4%** top-1 at **146 MFLOPs** (1.0× model) [3].

These works establish key motifs later reused in TinyML: depthwise ops, channel bottlenecks, and memory-aware block design.

### 2.2 Compression and Quantization

Deep Compression (pruning + quantization + Huffman coding) showed dramatic storage reduction: **35×** for AlexNet and **49×** for VGG-16 with negligible accuracy loss [4]. Integer-only inference pipelines later enabled practical 8-bit deployment on edge hardware [5]. Compression alone is insufficient for MCUs if intermediate activation tensors violate SRAM limits; thus architecture-level memory planning is required.

### 2.3 Hardware-Aware NAS

MnasNet introduced latency-aware NAS objectives [6], and FBNet demonstrated differentiable hardware-aware search [7]. Once-for-All (OFA) decoupled training from specialization through a supernet paradigm [8]. These methods were foundational but mostly smartphone-oriented; MCU constraints are typically tighter and require explicit peak-memory control.

### 2.4 TinyML Inference Stacks for MCUs

CMSIS-NN provides optimized kernels for Arm Cortex-M and reports up to **4.6×** speedup over prior baselines [9].  
MCUNet jointly optimizes model architecture and inference engine for microcontrollers, reporting **70.7%** ImageNet top-1 within MCU memory budgets and **3.4×–18.6×** speedups with **1.3×–3.6×** lower memory than TensorFlow Lite Micro [10].  
MCUNetV2 extends this line with improved memory scheduling and patch-based execution for tighter SRAM constraints [11].

### 2.5 Benchmarking Context

MLPerf Tiny standardized embedded ML evaluation tasks and metrics, improving reproducibility for low-power deployment research [12]. The benchmark movement underscores that architecture results are meaningful only when tied to concrete hardware/runtime measurements.

---

## 3. Methodology

## 3.1 Research Design

This thesis adopts a **hardware-aware architecture co-design methodology** suitable for direct implementation:

1. Define deployment envelope (SRAM, Flash, latency, energy).
2. Construct MCU-friendly architecture search space.
3. Run multi-objective NAS with hard memory constraints.
4. Perform quantization-aware training (QAT) and integer export.
5. Validate on target hardware with cycle-accurate and on-device profiling.

## 3.2 Target Constraints

For realism, the methodology uses typical TinyML limits:

- Peak SRAM: ≤256 KB  
- Flash: ≤1 MB  
- Integer-only inference (int8 activations/weights where possible)  
- Real-time target latency set by application (e.g., 50–200 ms/image)

## 3.3 Architecture Search Space

Candidate blocks:

- Depthwise-separable conv
- Inverted residual blocks (expansion ratios e ∈ {2, 3, 4, 6})
- Kernel sizes {3, 5}
- Optional squeeze-and-excitation where budget permits
- Stage-wise channel multipliers constrained to 8/16-aligned widths for kernel efficiency

## 3.4 Objective Function

A constrained multi-objective objective is used:

\[
\max_{\alpha} \ \text{Acc}(\alpha) - \lambda_1 \log(\text{Latency}(\alpha)) - \lambda_2 \log(\text{Energy}(\alpha))
\]

Subject to:

\[
\text{PeakSRAM}(\alpha) \le S_{\max}, \quad \text{Flash}(\alpha) \le F_{\max}
\]

where \(\alpha\) is the architecture configuration.

## 3.5 Training and Deployment Pipeline

- Data preprocessing and augmentation suitable for embedded robustness.
- Supernet or evolutionary NAS training.
- QAT to preserve accuracy after int8 conversion.
- Export to TFLM/CMSIS-NN/MCUNet runtime backends.
- Profile metrics: top-1 accuracy, latency (ms), peak SRAM (KB), Flash (KB), energy per inference (mJ).

## 3.6 Statistical Analysis

For reproducible experimentation, each model should be run across multiple seeds and repeated hardware measurements. Report mean ± std and confidence intervals where possible.

---

## 4. Results (Quantitative Synthesis from Published Studies)

## 4.1 Backbone Efficiency Trends

| Model | ImageNet Top-1 (%) | Compute |
|---|---:|---:|
| MobileNetV1 (1.0) [1] | 70.6 | 569M mult-adds |
| MobileNetV2 (1.0) [2] | 72.0 | 300M mult-adds |
| ShuffleNetV2 (1.0) [3] | 69.4 | 146 MFLOPs |

**Derived comparisons:**
- MobileNetV2 vs MobileNetV1:
  - Compute reduction: \((569-300)/569 = 47.3\%\)
  - Accuracy gain: \(+1.4\) points.
- ShuffleNetV2 vs MobileNetV2:
  - Compute reduction: \((300-146)/300 = 51.3\%\)
  - Accuracy change: \(-2.6\) points.

This quantifies the central trade-off: large compute savings can be achieved with moderate-to-significant accuracy variation.

## 4.2 Compression Effects

| Method | Reported Reduction |
|---|---:|
| Deep Compression on AlexNet [4] | 35× smaller |
| Deep Compression on VGG-16 [4] | 49× smaller |

Converted to percent storage reduction:
- AlexNet: \(1 - 1/35 = 97.1\%\) reduction.
- VGG-16: \(1 - 1/49 = 98.0\%\) reduction.

These are substantial, but not sufficient alone for MCU deployment unless activation memory is also controlled.

## 4.3 MCU Inference Stack Gains

| System | Quantitative Result |
|---|---|
| CMSIS-NN [9] | Up to 4.6× runtime speedup on Cortex-M |
| MCUNet [10] | 70.7% ImageNet top-1 under MCU memory budgets |
| MCUNet TinyEngine vs TFLM [10] | 3.4×–18.6× speedup; 1.3×–3.6× lower memory |

Derived latency/memory implications from MCUNet speedup factors:
- Latency reduction equivalent: **70.6% to 94.6%**.
- Memory-use reduction equivalent: **23.1% to 72.2%**.

## 4.4 Interpretation

Three quantitative conclusions emerge:

1. **Architecture matters before compression**: Efficient primitives (depthwise/inverted residual) halve compute while preserving or improving accuracy [1][2].
2. **Kernel/runtime co-design is decisive on MCU**: Compiler/kernel stack gains (CMSIS-NN, TinyEngine) are multiplicative with architecture gains [9][10].
3. **MCU-specific NAS closes the accuracy gap**: MCUNet-level results indicate ImageNet-scale accuracy is feasible under true MCU memory limits [10].

---

## 5. Discussion

The literature indicates that treating architecture design independently from deployment stack underestimates achievable performance. MCU-targeted systems benefit from **joint optimization** across:

- Model graph structure
- Operator implementation (kernel tiling, fusion, scheduling)
- Memory planning (peak activation management)
- Quantization and integer arithmetic behavior

A key practical insight is that **peak activation memory**, not only parameter size, is often the hard bottleneck on MCUs.

---

## 6. Limitations

- This thesis chapter reports published results rather than newly collected experimental runs.
- Cross-paper comparisons are affected by differing datasets, preprocessing, toolchains, and hardware.
- Future work should execute a controlled head-to-head benchmark on identical MCU boards and software stacks.

---

## 7. Conclusion

Neural architecture design for MCU image classification is fundamentally a co-design problem. Published evidence shows that combining efficient CNN blocks, compression/quantization, and hardware-aware NAS with MCU-optimized runtimes yields large practical gains. Reported quantitative improvements—up to **18.6×** inference speedup and successful **70.7%** ImageNet top-1 under microcontroller memory constraints—indicate that high-quality vision inference on MCUs is now technically viable, provided design decisions are hardware-first from the outset.

---

## References

1. Howard, A. G., et al. (2017). *MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications*. arXiv:1704.04861.  
2. Sandler, M., Howard, A., Zhu, M., Zhmoginov, A., & Chen, L.-C. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks*. CVPR.  
3. Ma, N., Zhang, X., Zheng, H.-T., & Sun, J. (2018). *ShuffleNet V2: Practical Guidelines for Efficient CNN Architecture Design*. ECCV.  
4. Han, S., Mao, H., & Dally, W. J. (2016). *Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding*. ICLR.  
5. Jacob, B., et al. (2018). *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*. CVPR.  
6. Tan, M., et al. (2019). *MnasNet: Platform-Aware Neural Architecture Search for Mobile*. CVPR.  
7. Wu, B., et al. (2019). *FBNet: Hardware-Aware Efficient ConvNet Design via Differentiable Neural Architecture Search*. CVPR.  
8. Cai, H., Zhu, L., & Han, S. (2020). *Once-for-All: Train One Network and Specialize it for Efficient Deployment*. ICLR.  
9. Lai, L., Suda, N., & Chandra, V. (2018). *CMSIS-NN: Efficient Neural Network Kernels for Arm Cortex-M CPUs*. arXiv:1801.06601.  
10. Lin, J., Chen, W.-M., Lin, Y., Cohn, J., Gan, C., & Han, S. (2020). *MCUNet: Tiny Deep Learning on IoT Devices*. NeurIPS.  
11. Lin, J., et al. (2021). *MCUNetV2: Memory-Efficient Patch-based Inference for Tiny Deep Learning*. NeurIPS.  
12. Banbury, C. R., et al. (2021). *MLPerf Tiny Benchmark*. arXiv:2106.07597.

---

If you want, I can next generate a **submission-ready version** with: title page, declaration, acknowledgments, list of figures/tables, and a formatted citation style (APA/IEEE), plus an appendix with a reproducible experimental protocol (board specs, scripts, and metric definitions).
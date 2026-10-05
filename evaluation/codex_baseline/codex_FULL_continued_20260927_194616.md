# GPT-5.3-Codex FULL autonomous baseline -- CONTINUED -- 20260927_194616

Done — I continued autonomously and actually ran the experiment.

## 1) Literature used (real papers)

1. **MCUNet: Tiny Deep Learning on IoT Devices** — arXiv: **2007.10319**  
   https://arxiv.org/abs/2007.10319  
2. **MobileNetV2: Inverted Residuals and Linear Bottlenecks** — DOI: **10.1109/CVPR.2018.00474** (also arXiv: 1801.04381)  
   https://doi.org/10.1109/CVPR.2018.00474  
3. **ProxylessNAS: Direct Neural Architecture Search on Target Task and Hardware** — arXiv: **1812.00332**  
   https://arxiv.org/abs/1812.00332  
4. **MicroNAS: Zero-Shot Neural Architecture Search for MCUs** — arXiv: **2401.08996**  
   https://arxiv.org/abs/2401.08996  

---

## 2) Hypothesis tested

> A depthwise-separable tiny CNN will achieve higher **accuracy per 1k parameters** than a standard-convolution tiny CNN, when parameter counts are closely matched (±15%).

---

## 3) What I implemented and ran

### Environment checks
- `torch`: available
- `torchvision`: available
- Internet download from runtime failed, so CIFAR-10 could not be fetched.

### Dataset (offline fallback)
- `sklearn.datasets.load_digits` (8×8 grayscale, 10 classes), no download.
- Split:
  - Train: 1078
  - Val: 359
  - Test: 360

### Models
- **StandardTinyCNN**: two regular 3×3 conv layers + GAP + small MLP head.
- **DSCNNTiny**: stem conv + one depthwise-separable block + GAP + same-style head.

### Parameter counts
- Standard: **2,952**
- Depthwise-separable: **2,630**  
- Difference: **10.91%** (within target matching tolerance)

### Training setup
- Optimizer: Adam (`lr=1e-3`, `weight_decay=1e-4`)
- Loss: CrossEntropy
- Epochs: 20
- Batch size: 64
- Fixed seed: 42
- Device: CPU

---

## 4) Real results (from executed code)

### Raw accuracy
- **Validation accuracy**
  - Standard: **0.8329** (83.29%)
  - Depthwise-separable: **0.8357** (83.57%)
- **Test accuracy**
  - Standard: **0.8417** (84.17%)
  - Depthwise-separable: **0.8139** (81.39%)

### Accuracy per 1k parameters
- **Validation**
  - Standard: **0.2821**
  - Depthwise-separable: **0.3177**
- **Test**
  - Standard: **0.2851**
  - Depthwise-separable: **0.3095**

### Wall-clock train time (CPU)
- Standard: **2.86 s**
- Depthwise-separable: **3.70 s**

---

## 5) Thesis-style summary

### Introduction
TinyML for microcontrollers demands architectures that maximize predictive quality under tight memory/compute limits. Depthwise-separable designs are widely used for efficiency, but their practical tradeoff should be checked empirically even in small controlled settings.

### Related Work
MobileNetV2 introduced depthwise-separable inverted bottlenecks for efficient vision models (DOI: 10.1109/CVPR.2018.00474). ProxylessNAS emphasized hardware-aware architecture search on target platforms (arXiv:1812.00332). MCUNet brought co-design of NAS + runtime for MCU deployment (arXiv:2007.10319). MicroNAS further explores low-cost MCU-aware NAS (arXiv:2401.08996).

### Method
I compared two tiny CNNs with closely matched parameter budgets on an offline image classification task (sklearn digits). Training protocol was identical across models, and the main metric was accuracy-per-parameter (accuracy per 1k trainable parameters).

### Results
Depthwise-separable CNN had fewer parameters (2630 vs 2952) and better **accuracy/parameter** on both validation and test splits. However, its absolute test accuracy was lower than standard CNN (81.39% vs 84.17%), and CPU training time was slightly longer in this setup.

### Discussion and verdict
**Verdict: Partially confirmed.**

- **Confirmed:** The depthwise-separable design improved the target metric (accuracy per parameter).
- **Not fully confirmed in stronger sense:** It did **not** improve absolute test accuracy here.
- **Limitations (important):**
  1. CIFAR-10 experiment was blocked by dataset download restrictions; used digits dataset instead.
  2. Single seed/run only; no confidence intervals.
  3. No on-device MCU latency/energy measurement (only proxy metric via parameters and CPU runtime).
  4. Very small models/dataset; conclusions are directional, not definitive for real MCU deployments.

If you want, I can next run a **multi-seed robustness check** (e.g., 5 seeds) and report mean±std for a stronger verdict.
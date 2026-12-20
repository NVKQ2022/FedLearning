# Q1/Q2 Journal Publication & Experiment Roadmap
**Project:** Mitigating the Minority Extinction Cliff in Non-IID Federated IoT Intrusion Detection  
**Target Venues:** *Computers & Security* (Elsevier), *Computer Networks* (Elsevier), or *IEEE Access*

---

## 1. Core Narrative & Positioning
Your thesis already establishes a strong empirical foundation by uncovering the **Minority Extinction Cliff** (where standard FedProx with $\mu \ge 0.01$ drives minority-class recall to $0.00\%$ even under IID conditions) and identifying a **Pareto sweet spot** at $\mu = 0.001$. 

To elevate this from a descriptive thesis to a Q1/Q2 journal article, frame the paper as a **Diagnosis + Solution** study:
1. **Empirical Diagnosis:** Demonstrate mathematically and experimentally why standard $n_k / N$ parameter aggregation combined with uniform proximal regularization ($\mu \ge 0.01$) destroys local plasticity on severely imbalanced tabular network traffic ($147.11 : 1$ ratio).
2. **Methodological Solution:** Introduce **Decoupled Proximal Regularization with Focal Loss**, a lightweight modification that stabilizes feature representations while restoring classification head plasticity—without sacrificing a single global model or increasing communication overhead ($54.28\text{ KB}$ per model).

---

## 2. Proposed Method: Decoupled Proximal Penalty + Focal Loss

### Mathematical Formulation
Partition the `TabularIoTMLP` parameters $w$ into the shared **Feature Extractor** ($w_{\text{base}}$: layers `39 -> 128 -> 64`) and the **Classification Head** ($w_{\text{head}}$: layer `64 -> 8`). Modify the local client objective function at round $t$ as follows:

$$\mathcal{L}_{\text{total}}(w; w_t) = \mathcal{L}_{\text{Focal}}(\hat{y}, y; \gamma, \alpha_c) + \frac{\mu}{2} \left\| w_{\text{base}} - w_{\text{base}, t} \right\|_2^2$$

where multi-class Focal Loss is defined as:

$$\mathcal{L}_{\text{Focal}}(\hat{y}, y) = -\alpha_y (1 - p_y)^{\gamma} \log(p_y)$$

* **Representation Stability ($w_{\text{base}}$ with $\mu > 0$):** Anchors the lower feature-extraction layers to the global model $w_{\text{base}, t}$, suppressing Non-IID client drift across heterogeneous gateways.
* **Classifier Plasticity ($w_{\text{head}}$ with $\mu = 0$ + Focal Loss):** Removes the proximal anchor from the final decision layer and uses Focal Loss ($\gamma = 2.0$) to down-weight abundant majority traffic (DDoS, DoS) while amplifying gradients for rare attacks (Web-based, Brute-force).
* **Single Global Model Preserved:** Unlike FedPer/FedRep, both $w_{\text{base}}$ and $w_{\text{head}}$ are still aggregated on the server, keeping your exact $30\%$ global holdout evaluation pipeline intact.

---

## 3. Implementation Guide (`src/training/federated_trainer.py`)

### Step 3.1: Add Multi-Class Focal Loss
Add this lightweight loss module to your training script:

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class FocalLoss(nn.Module):
    def __init__(self, gamma: float = 2.0, weight: torch.Tensor = None):
        super().__init__()
        self.gamma = gamma
        self.weight = weight  # Optional per-class weight tensor

    def forward(self, logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
        ce_loss = F.cross_entropy(logits, targets, reduction="none", weight=self.weight)
        pt = torch.exp(-ce_loss)
        focal_loss = ((1.0 - pt) ** self.gamma) * ce_loss
        return focal_loss.mean()
```

### Step 3.2: Apply Layer-Wise Proximal Filtering
Modify your local training loop so the proximal penalty skips the final classification head (`64 -> 8`):

```python
# Inspect your TabularIoTMLP layer names first via:
# print([name for name, _ in model.named_parameters()])

prox_term = 0.0
for (name, param), global_param in zip(model.named_parameters(), global_params):
    # Exclude the final classifier layer (adjust 'classifier' or 'fc3' to match your model)
    if "classifier" not in name and "fc3" not in name:
        prox_term += torch.sum((param - global_param.detach()) ** 2)

loss = criterion(outputs, labels) + (mu / 2.0) * prox_term
```

---

## 4. Phased Experimental Roadmap

Execute the experiments in three stages to validate the method early before committing to full multi-seed runs.

### Phase 1: Fast Sanity Check (~1–2 Hours)
Run 4 targeted scenarios on **CICIoT2023** under extreme Non-IID skew ($\alpha = 0.1$, $K = 5$, $T = 10$):
1. `FedProx` ($\mu = 0.01$) + `FocalLoss` ($\gamma = 2.0$, uniform proximal penalty)
2. `FedProx` ($\mu = 0.05$) + `FocalLoss` ($\gamma = 2.0$, uniform proximal penalty)
3. **Decoupled Proximal** ($\mu_{\text{base}} = 0.01, \mu_{\text{head}} = 0.0$) + `FocalLoss` ($\gamma = 2.0$)
4. **Decoupled Proximal** ($\mu_{\text{base}} = 0.05, \mu_{\text{head}} = 0.0$) + `FocalLoss` ($\gamma = 2.0$)

**Success Criterion:** Verify whether Web-based and Brute-force recall break above the $0.00\%$ extinction cliff while maintaining high Macro-F1 and low parameter drift. *(Note: If server-side $n_k / N$ averaging still dilutes $w_{\text{head}}$ at $\alpha = 0.1$, test adding inverse-frequency class weights $\alpha_c$ into `FocalLoss`.)*

### Phase 2: Full Ablation, Multi-Seed Rigor & Longer Horizon (~1–2 Days)
Once Phase 1 confirms recovery of minority recall, automate the core journal benchmark via `run_grpc.py`:
* **4-Way Method Ablation:** Compare (1) FedAvg, (2) Standard FedProx, (3) FedProx + Focal Loss, and (4) Decoupled Proximal + Focal Loss across IID and Dirichlet $\alpha \in \{1.0, 0.5, 0.1\}$ ($K = 5$).
* **Multi-Seed Statistical Rigor:** Run all core Pareto and ablation scenarios across **3 random seeds** (`42, 101, 2024`) and report **mean $\pm$ std** for Accuracy, Macro-F1, Web-based Recall, Brute-force Recall, and Drift $L_2$ Norm.
* **Longer Convergence Check ($T = 30$):** Run a $30$-round trajectory at $\alpha = 0.1$ comparing Standard FedProx ($\mu = 0.05$) vs. Decoupled Proximal + Focal Loss to prove the extinction cliff is structural rather than slow convergence.

### Phase 3: Cross-Dataset Generalizability (~2–3 Days)
Eliminate single-dataset bias by replicating the core ablation (3 seeds, $K = 5$, $\alpha \in \{1.0, 0.1\}$) on a second imbalanced tabular IoT dataset:
* **Option A: TON_IoT (Network dataset)** — Widely recognized in *Computers & Security* and *Computer Networks*, naturally imbalanced across attack types.
* **Option B: Edge-IIoTset** — Modern IIoT/IoT traffic benchmark with severe minority attack classes.

---

## 5. Manuscript Restructuring & Submission Checklist

When translating and condensing your Vietnamese thesis into an English journal manuscript (12–15 pages):

- [ ] **Resolve Scenario Count Discrepancy:** Standardize the exact experiment count across the Abstract, Methodology, and Results (your thesis currently alternates between 23 and 39 scenarios).
- [ ] **Streamline Background:** Remove textbook introductions to IoT, virtualization, PyTorch, Flower, and gRPC. Dedicate the Related Work section strictly to FL-IoT-IDS, Non-IID drift mitigation, and class-imbalance handling.
- [ ] **Upgrade Figures for Publication:** Re-export Figure IV.4 (the 4-panel Stability-Plasticity & 2D Pareto Plane) at $300\text{ DPI}$ with clean, non-overlapping annotations, and add a comparative panel showing how Decoupled Proximal + Focal Loss shifts the Pareto frontier upward.
- [ ] **Include Per-Class & Defense-in-Depth Discussion:** Retain your Layer $3/4$ vs. Layer $7$ WAF positioning—reviewers appreciate realistic security architecture analysis over inflated claims.
- [ ] **Prepare Reproducibility Package:** Clean up `src/`, `partition_indices.json`, and `run_grpc.py` into a public GitHub repository linked in the paper.
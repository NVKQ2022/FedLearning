# 🌐 FL-IoT-IDS: Federated Learning-based IoT Intrusion Detection System in Non-IID Environments

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-orange.svg)](https://pytorch.org/)
[![Flower](https://img.shields.io/badge/Flower-FL%20Framework-brightgreen.svg)](https://flower.ai/)
[![Dataset](https://img.shields.io/badge/Dataset-CICIoT2023-lightgrey.svg)](https://www.unb.ca/cic/datasets/iotdataset-2023.html)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 Project Overview

* **Vietnamese Title:** *Xây dựng và đánh giá prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu non-IID*
* **English Title:** *Development and evaluation of an IoT intrusion detection system prototype using Federated Learning in non-IID data environments*
* **Author:** Nguyễn Việt Kỳ Quân (Student ID: 23521267)
* **Supervisor:** PGS.TS Lê Trung Quân
* **Institution:** Faculty of Computer Networks and Communications, University of Information Technology (UIT - VNU-HCM)
* **Timeline:** 15/09/2026 – 17/12/2026

---

## 🚀 Interactive Notebooks (Google Colab)

Run full experiments directly in your browser with zero local setup:

| Notebook | Focus & Methodology | Colab Quick Link |
| :--- | :--- | :--- |
| **Flower Distributed FL (gRPC)** | Standalone Flower server & $K \in \{5, 7, 10\}$ edge clients via multi-process gRPC over TCP/IP sockets (`MultiClassFocalLoss`, $\gamma=2.0$) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/flower_distributed_grpc_pipeline.ipynb) |
| **Federated Simulation Pipeline** | End-to-end PyTorch FL loop benchmarking IID (FedAvg) vs. Dirichlet Non-IID $\alpha \in \{1.0, 0.5, 0.1\}$ (FedAvg & FedProx) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/federated_training_pipeline.ipynb) |
| **Centralized Baselines (E1)** | Centralized `TabularIoTMLPModel` ($13,896$ params) supporting both **Balanced** and **Unweighted** `MultiClassFocalLoss` ($\gamma=2.0$) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/centralized_training_pipeline.ipynb) |
| **Local-Only Baselines (E0)** | Non-collaborative isolated client training across IID and Dirichlet $\alpha \in \{1.0, 0.5, 0.1\}$ using unweighted Focal Loss | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/local_only_baseline.ipynb) |
| **Comprehensive EDA** | Statistical diagnosis, heavy-tail skewness ($147.11:1$), and Dirichlet client heterogeneity visualization | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/comprehensive_eda.ipynb) |
| **Multi-Scenario Benchmark Suite** | Automated experiment orchestrator and Colab runner across FL scenarios | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NVKQ2022/FedLearning/blob/main/notebooks/colab_experiment_runner.ipynb) |

---

## 🎯 Motivation & Problem Statement

Internet of Things (IoT) ecosystems are expanding rapidly, presenting massive attack surfaces susceptible to multi-vector cyber threats (DDoS, DoS, Reconnaissance, Spoofing, Mirai, Brute Force, Web attacks). Traditional Centralized Intrusion Detection Systems (IDS) require aggregating massive, highly sensitive edge network flows to a central cloud server, raising severe privacy concerns, high bandwidth strain, and single-point-of-failure vulnerabilities.

**Federated Learning (FL)** presents a privacy-preserving paradigm by training local models on distributed client devices and only exchanging model parameters with an aggregation server. However, real-world IoT deployments present significant **statistical heterogeneity (Non-IID data)**:
1. **Label Skew:** Certain IoT devices encounter specific attack vectors more frequently than others.
2. **Client Drift:** Non-IID distributions cause local optimization trajectories to diverge, degrading global convergence and catastrophic forgetting on minority attack classes.
3. **Resource Constraints:** Edge IoT gateways have limited compute and bandwidth budgets.

This project focuses on building an empirical, highly reproducible **FL-IDS prototype** using **PyTorch** and **Flower (`flwr`)**, benchmarking **FedAvg** vs. **FedProx** under controlled Dirichlet-partitioned Non-IID scenarios on the **CICIoT2023** dataset.

```
                    ┌─────────────────────────┐
                    │   Federated Server      │
                    │   - Aggregator (FedAvg/ │
                    │     FedProx)            │
                    │   - Global Evaluation   │
                    └───────────┬─────────────┘
                                │ (Weights w_t)
                 ▲ (Δw_k)       │
            ┌────┴──────────────┼───────────────┐
            │                   │               │
    ┌───────▼────────┐  ┌───────▼────────┐  ┌───▼────────────┐
    │ Client 1 (IoT) │  │ Client 2 (IoT) │  │ Client K (IoT) │
    │ Local MLP      │  │ Local MLP      │  │ Local MLP      │
    │ Non-IID Data 1 │  │ Non-IID Data 2 │  │ Non-IID Data K │
    └────────────────┘  └────────────────┘  └────────────────┘
```

---

## 🏗️ System Architecture

The prototype is decoupled into 4 modular layers:

```mermaid
flowchart TD
    subgraph Layer1["1. Data & Partition Layer"]
        D1["CICIoT2023 Network Flows (5.1M+ samples)"] --> D2["Preprocessing & Cleaning (Scaling, Encoders, Imputation)"]
        D2 --> D3["Data Partitioner (IID vs. Dirichlet Non-IID α = 1.0, 0.5, 0.1)"]
    end

    subgraph Layer2["2. Federated Client Layer"]
        C1["Local Dataset & DataLoader"] --> C2["Local MLP Architecture"]
        C2 --> C3["Local Trainer (MultiClassFocalLoss + Proximal Penalty for FedProx)"]
        C3 --> C4["Local Validation & Parameter Serializer"]
    end

    subgraph Layer3["3. Federated Server Layer"]
        S1["Global Model Initialization"] --> S2["Client Selection & Broadcast"]
        S2 --> S3["Model Aggregation (FedAvg / FedProx Aggregator)"]
        S3 --> S4["Global Validation on Holdout Test Set"]
    end

    subgraph Layer4["4. Evaluation & Monitoring Layer"]
        E1["Model Metrics (Accuracy, Macro-F1, Minority Recall, Confusion Matrix)"]
        E2["System Metrics (Wall-clock Time, Convergence Rounds, Comm Cost, CPU/RAM Footprint)"]
    end

    Layer1 --> Layer2
    Layer2 <== "Model Updates (Weights / Gradients)" ==> Layer3
    Layer3 --> Layer4
    Layer2 --> Layer4
```

---

## 📊 Dataset & Exploratory Data Analysis (EDA)

The core benchmark utilizes **CICIoT2023**, containing **5,116,391 network flows** across 39 tabular features.

### 1. Attack Class Distribution (8 Grouped Classes)

| Group Class | Sample Count | Percentage (%) | Imbalance Ratio (vs. Largest) |
| :--- | :--- | :--- | :--- |
| **DDoS** | 1,922,002 | 37.57% | 1.000 |
| **Benign** | 1,098,191 | 21.46% | 0.571 |
| **DoS** | 730,344 | 14.27% | 0.380 |
| **Recon** | 690,534 | 13.50% | 0.359 |
| **Spoof** | 426,604 | 8.34% | 0.222 |
| **Mirai** | 210,823 | 4.12% | 0.110 |
| **Web-based** *(Minority)* | 24,829 | 0.49% | 0.013 |
| **Brute-force** *(Minority)* | 13,064 | 0.26% | 0.007 |
| **Total** | **5,116,391** | **100.0%** | — |

> ⚠️ **Key Observation:** Severe class imbalance exists for `Web-based` (0.49%) and `Brute-force` (0.26%). Under high non-IID partition ($\alpha=0.1$), these minority classes can be easily forgotten by the global model, making **Macro-F1** and **Minority Recall** mandatory evaluation criteria.

### 2. Feature Summary (39 Network-Flow Attributes)
* **Statistical Flow Metrics:** `IAT` (Inter-Arrival Time), `Rate`, `Tot sum`, `Tot size`, `AVG`, `Std`, `Variance`, `Min`, `Max`, `Number`
* **Transport & Protocol Flags:** `Protocol Type`, `Header_Length`, `Time_To_Live`, `fin_flag_number`, `syn_flag_number`, `rst_flag_number`, `psh_flag_number`, `ack_flag_number`, `ece_flag_number`, `cwr_flag_number`, flag counts (`fin_count`, `syn_count`, `rst_count`, `ack_count`)
* **Application Protocols & L2/L3 Identifiers:** `HTTP`, `HTTPS`, `DNS`, `Telnet`, `SMTP`, `SSH`, `IRC`, `TCP`, `UDP`, `DHCP`, `ARP`, `ICMP`, `IGMP`, `IPv`, `LLC`

---

## 🧠 Federated Learning Strategies

### 1. FedAvg (Federated Averaging Baseline)
Aggregates parameters based on the relative sample volume of each client:
$$w_{t+1} = \sum_{k=1}^K \frac{n_k}{N} w_{t+1}^k$$

### 2. FedProx (Federated Proximal Optimization)
Addresses client drift in Non-IID distributions by adding a proximal penalty to the local objective function:
$$\min_{w} h_k(w; w_t) = F_k(w) + \frac{\mu}{2} \|w - w_t\|^2$$
* $\mu \ge 0$: Proximal regularization coefficient constraining local updates from wandering too far from the global model $w_t$.

### 3. Non-IID Dirichlet Partitioning
Client class distributions $p_c \sim \text{Dir}(\alpha)$ are generated across 3 distinct heterogeneity tiers:
* **$\alpha = 1.0$:** Mild statistical heterogeneity.
* **$\alpha = 0.5$:** Moderate statistical heterogeneity.
* **$\alpha = 0.1$:** Severe statistical heterogeneity (extreme label skew).

---

## 🧪 Experimental Benchmark Matrix (44 Completed Scenarios)

All experiments use a strict **leakage-free 60 / 10 / 30 split** (`3,069,833` Train Pool / `511,640` Server Validation / `1,534,918` Global Holdout Test) with `RobustScaler` fitted exclusively on the 60% train pool, evaluating `TabularIoTMLPModel` (`39 -> 128 -> 64 -> 8`, **13,896 parameters = 54.28 KB** FP32) and `MultiClassFocalLoss` ($\gamma=2.0$):

| ID | Configuration (# Runs) | Aggregation & Loss | Partition Setting | Key Finding / Role |
| :--- | :--- | :--- | :--- | :--- |
| **E0** | Local-Only Baselines (`4`) | Unweighted Focal, 20 epochs local (`0` Comm) | IID & $\alpha \in \{1.0, 0.5, 0.1\}$ ($K=5$) | Measures isolated-client baseline & exposes *Local Illusion* ($94.85\%$ local acc vs. $26.88\%$ Global Macro-F1 at $\alpha=0.1$) |
| **E1** | Centralized Baselines (`2`) | Balanced Focal (`78.69%` Acc / `63.70%` F1) & Unweighted Focal (`84.60%` Acc / `68.13%` F1) | Centralized (`3.07M` train) | Isolates class-weighting effect (`Web` $52.41\% \to 2.15\%$) & provides fair unweighted upper bound |
| **E2** | Homogeneous IID FL (`5`) | FedAvg ($\mu=0$) & FedProx ($\mu \in \{0.001..0.05\}$), Unweighted Focal | Stratified IID ($K=5$) | Baseline `84.52%` Acc / `67.75%` F1 (`Mirai` `99.69%`, `Web` `0.85%`); `Brute-force` drops to `0.00%` at $\mu \ge 0.01$ |
| **E3** | Mild Non-IID FL (`13`) | FedAvg ($K=5$) & FedProx ($\mu \times K \in \{5, 7, 10\}$) | Dirichlet $\alpha=1.0$ | Stable scaling at $\mu=0.001$ (`66.28% -> 64.87%` F1 across $K=5..10$) |
| **E4** | Moderate Non-IID FL (`5`) | FedAvg & FedProx ($\mu \in \{0.001..0.05\}$) | Dirichlet $\alpha=0.5$ ($K=5$) | Inflection point (`64.73%` F1 with FedAvg, Drift increases to `13.30`) |
| **E5** | Severe Non-IID FL (`13`) | FedAvg ($K=5$) & FedProx ($\mu \times K \in \{5, 7, 10\}$) | Dirichlet $\alpha=0.1$ | Peak `57.42%` Macro-F1 at $\mu=0.001$ (`+30.54%` over Local-Only); Dilution Barrier at $K \ge 7$ (`36.82%`) |
| **E6** | IID Scalability (`2`) | FedAvg ($K=7, 10$) | Stratified IID | Linear comm (`5.30 -> 7.42 -> 10.60 MB`), stable F1 (`67.75% -> 67.28%`), straggler profiling |

### Evaluation & System Resource Highlights
* **Classification Performance:** Accuracy, Macro-F1, Per-Class P/R/F1, Minority Recall (`Web-based` & `Brute-force`), Normalized Confusion Matrix across `1,534,918` holdout flows.
* **System & Edge CPU/RAM Benchmark (`reports/edge_resource_benchmark.json`):** Single-thread CPU inference averages **`15.95 µs/flow`** (`62,102.9 flows/s` at $B=1$; `2.05M flows/s` at $B=64$), **360.36 MB** inference Peak RSS, **500.66–541.39 MB** client training Peak RSS (`+0.53 MB` overhead for FedProx), and **27.0–48.0 min** wall-clock execution across E2–E6 gRPC runs.

---

## 📁 Repository Structure

```text
FedLearning/
├── datasets/                    # Local CICIoT2023 CSVs (ignored in git)
├── notebooks/                   # 6 Jupyter/Colab reproducible pipelines (E0, E1, E2-E6 gRPC, EDA)
├── src/                         # Implemented modular Python package
│   ├── base/                    # Abstract base interfaces (model, loss, partitioner, strategy, trainer)
│   ├── data/                    # Leakage-free RobustScaler preprocessing & IID/Dirichlet partitioners
│   ├── eda/                     # Statistical skewness, entropy & visualization utilities
│   ├── models/                  # TabularIoTMLPModel (13,896 params, no BatchNorm)
│   ├── losses/                  # MultiClassFocalLoss & weighted/unweighted loss factory
│   ├── optimizers/              # AdamW / Adam / SGD builders
│   ├── training/                # CentralizedTrainer & FederatedClientTrainer (FedProx in-batch penalty)
│   ├── evaluation/              # Holdout evaluator (Macro-F1, Minority Recall, Confusion Matrix) & Local-Global Class Gap diagnostics (`class_gap.py`)
│   ├── federated/               # FlowerIoTClient, TrackingStrategyWrapper, grpc_runner.py, scenario.py, config runner (`experiment_runner.py`)
│   └── utils/                   # ExperimentConfig dataclasses (YAML/JSON save/load) & deterministic seed utilities
├── configs/                     # Declarative YAML configs (live demo & E5 Non-IID reproduction)
├── scripts/                     # Config runner (`run_experiment.py`), edge CPU/RAM benchmark & figure scripts
├── scenarios/                   # 44 completed scenario directories with metrics.json, plots & logs
├── reports/                     # EDA summaries & edge_resource_benchmark.json
├── tests/                       # Automated pytest suite (56 unit tests) + PyTorch/Flower integration verification
├── docs/                        # Architecture & thesis alignment documentation
├── thesis_proposal/             # Official UIT thesis proposal (DeCuongChiTiet_KLTN.md)
├── thesis_report/               # Modular LaTeX report + 38-page compiled main.pdf & 17 figures
├── thesis_slides/               # Beamer 16:9 summary presentation (slides.tex & 13-page slides.pdf)
├── run_grpc.py                  # Standalone multi-process gRPC CLI orchestrator
├── build_report.sh              # One-command Tectonic PDF builder for thesis_report/main.pdf
└── requirements.txt             # Python dependencies
```

---

## 🚀 Getting Started

### 1. Environment, Tests & Build Commands

```bash
# Clone & install dependencies
git clone https://github.com/NVKQ2022/FedLearning.git
cd FedLearning
python3 -m venv venv && source venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt

# Run unit tests (56 tests) and Flower integration check
pytest -v
./venv/bin/python -m unittest tests/integration_flower_class_gap.py

# Run config-driven live demo (generates summary.md, plots, multi-seed mean±std, Local-Global Class Gap report)
./venv/bin/python scripts/run_experiment.py --config configs/demo_noniid_class_gap.yaml --synthetic-demo --execution-mode in_process --seeds 42,123 --output-root /tmp/fl_demo_out

# Run on full CICIoT2023 CSV via YAML config (E5 FedProx mu=0.001, alpha=0.1)
./venv/bin/python scripts/run_experiment.py --config configs/fedprox_noniid_alpha01.yaml --data-path datasets/CICIOT2023/merged_CICIOT2023_data.csv

# Profile edge single-thread CPU inference & isolated client RAM
python scripts/benchmark_edge_resources.py

# Compile thesis report PDF (38 pages) & summary presentation slides (13 pages)
./build_report.sh
./thesis_slides/build.sh
```

### 2. Dependencies (`requirements.txt`)
* `torch>=2.0.0`
* `flwr>=1.7.0`
* `scikit-learn>=1.3.0`
* `pandas>=2.0.0`
* `numpy>=1.24.0`
* `matplotlib>=3.7.0`
* `seaborn>=0.12.0`
* `psutil>=5.9.0`
* `tqdm>=4.65.0`
* `pyyaml>=6.0`

---

## 📚 Key References

1. **CICIoT2023 Benchmark:** Neto et al., *"CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment"*, Sensors, 2023.
2. **FedAvg:** McMahan et al., *"Communication-Efficient Learning of Deep Networks from Decentralized Data"*, AISTATS, 2017.
3. **FedProx:** Li et al., *"Federated Optimization in Heterogeneous Networks"*, MLSys, 2020.
4. **FL-IDS on Non-IID Data:** Huang et al., *"Federated learning-based IoT intrusion detection on non-IID data"*, GIoTS, 2022.
5. **Flower Framework:** Beutel et al., *"Flower: A Friendly Federated Learning Research Framework"*, arXiv:2007.14390.

---

*Graduation Thesis Project (2026 – 2027) | Faculty of Computer Networks and Communications, UIT - VNU-HCM*

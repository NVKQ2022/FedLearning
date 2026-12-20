# 🔬 FL-IoT-IDS Prototype: Báo cáo Thực nghiệm Chẩn đoán Các Vấn đề Cốt lõi của Federated Learning

- **Động cơ mô phỏng:** `Flower Simulation (Ray VCE)` + `FedScale Hardware/Network Emulator` (`experiment_runner.py`)
- **Tái lập mọi kịch bản:** Toàn bộ cấu hình đóng gói tại `configs/fl_phenomena/*.yaml`; lệnh tái lập bất kỳ kịch bản nào: `./venv/bin/fl-ids-sim --config <yaml> --output-root scenarios/fl_phenomena`

## 1. Bảng Tổng hợp Toàn bộ 20 Kịch bản Chẩn đoán

| ID | Axis | Acc (%) | Macro-F1 (%) | Minority Recall (%) | Mean L2 Drift | Loss Osc Std5 | Comm (MB) | Sim Rnd (s) | Class-Gap Alerts | FL Wall (s) |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `01_edge_centralized_upper_bound` | Axis 1: Statistical Skew | 83.68 | **78.50** | MITM:28.8%, Fingerprinting:72.8% | 0.0000 | 0.0245 | 0.00 | 0.000 | 0 | 0.0 |
| `02_edge_fedavg_iid_baseline` | Axis 1: Statistical Skew | 75.41 | **72.28** | MITM:91.4%, Fingerprinting:67.5% | 3.1101 | 0.0094 | 34.93 | 0.367 | 18 | 15.0 |
| `03_edge_fedavg_noniid_alpha05` | Axis 1: Statistical Skew | 71.67 | **68.06** | MITM:28.8%, Fingerprinting:52.6% | 3.3536 | 0.0101 | 34.93 | 0.468 | 42 | 14.5 |
| `04_edge_fedavg_noniid_alpha01` | Axis 1: Statistical Skew | 63.88 | **59.18** | MITM:99.3%, Fingerprinting:69.3% | 3.4886 | 0.0370 | 34.93 | 0.488 | 82 | 14.4 |
| `05_edge_fedavg_alpha01_e5_drift` | Axis 2: Drift & FedProx | 65.26 | **60.03** | MITM:100.0%, Fingerprinting:67.5% | 5.1461 | 0.0384 | 34.93 | 1.216 | 76 | 31.2 |
| `06_edge_fedprox_alpha01_e5_mu001` | Axis 2: Drift & FedProx | 65.52 | **60.69** | MITM:100.0%, Fingerprinting:67.5% | 3.5493 | 0.0305 | 34.93 | 1.756 | 60 | 43.6 |
| `07_edge_fedprox_alpha01_e5_mu01` | Axis 2: Drift & FedProx | 65.06 | **60.65** | MITM:100.0%, Fingerprinting:68.4% | 1.9099 | 0.0170 | 34.93 | 2.227 | 55 | 55.3 |
| `08_edge_fedprox_alpha01_e5_mu50_overreg` | Axis 2: Drift & FedProx | 58.46 | **50.39** | MITM:70.5%, Fingerprinting:48.2% | 0.6424 | 0.0213 | 34.93 | 2.335 | 79 | 58.2 |
| `09_edge_fedavg_k7_alpha01_ref` | Axis 3: Aggregation & Imbalance | 68.29 | **61.26** | MITM:89.9%, Fingerprinting:14.9% | 3.0835 | 0.0150 | 48.90 | 0.567 | 46 | 19.5 |
| `10_edge_fedmedian_k7_noniid_outlier_drop` | Axis 3: Aggregation & Imbalance | 63.82 | **55.17** | MITM:91.4%, Fingerprinting:21.9% | 3.1964 | 0.0199 | 48.90 | 0.428 | 70 | 14.7 |
| `11_edge_fedtrimmed_k7_noniid` | Axis 3: Aggregation & Imbalance | 64.84 | **56.36** | MITM:89.9%, Fingerprinting:21.9% | 3.1581 | 0.0183 | 48.90 | 0.540 | 65 | 18.6 |
| `12_edge_fedavg_weighted_loss_alpha01` | Axis 3: Aggregation & Imbalance | 63.68 | **58.82** | MITM:99.3%, Fingerprinting:69.3% | 3.4268 | 0.0329 | 34.93 | 0.625 | 72 | 18.2 |
| `13_edge_hetero_unbalanced_resnet` | Axis 4: System & Network Hetero | 64.58 | **59.16** | MITM:91.4%, Fingerprinting:69.3% | 3.9855 | 0.0374 | 34.93 | 7.990 | 69 | 27.9 |
| `14_edge_hetero_mitigated_cnn1d_fedprox` | Axis 4: System & Network Hetero | 44.08 | **33.11** | MITM:70.5%, Fingerprinting:0.0% | 2.1022 | 0.0464 | 10.96 | 7.612 | 125 | 73.4 |
| `15_edge_scale_k25_partial_alpha01` | Axis 5: Scaling & Partial Sampling | 56.19 | **39.65** | MITM:0.0%, Fingerprinting:0.0% | 2.3395 | 0.1471 | 41.91 | 0.360 | 104 | 9.2 |
| `16_edge_scale_k25_full_alpha01` | Axis 5: Scaling & Partial Sampling | 65.21 | **56.19** | MITM:9.3%, Fingerprinting:68.4% | 2.1753 | 0.0131 | 174.64 | 0.652 | 275 | 28.0 |
| `17_ton_iot_fedavg_alpha01` | Axis 6: Cross-Dataset | 63.19 | **47.78** | mitm:0.0% | 3.3182 | 0.0662 | 9.01 | 6.390 | 42 | 116.8 |
| `18_ton_iot_fedprox_mu001_alpha01` | Axis 6: Cross-Dataset | 61.44 | **45.37** | mitm:0.0% | 2.7582 | 0.0554 | 9.01 | 6.333 | 41 | 117.7 |
| `19_ciciot2023_fedavg_alpha01` | Axis 6: Cross-Dataset | 59.50 | **31.90** | Web-based:0.0%, Brute-force:6.6% | 3.9689 | 0.1086 | 5.30 | 1.248 | 30 | 20.2 |
| `20_ciciot2023_fedprox_mu001_alpha01` | Axis 6: Cross-Dataset | 60.42 | **31.20** | Web-based:0.0%, Brute-force:0.0% | 2.3944 | 0.1251 | 5.30 | 1.453 | 36 | 22.1 |

## 2. Phân tích Chuyên sâu Từng Vấn đề Của Federated Learning

### Vấn đề 1 & 2: Dị biệt Dữ liệu (Non-IID), Trôi dạt Trọng số (Client Drift) và Bẫy Over-Regularization (`FedProx` $\mu$)
- **Trần Centralized vs IID vs Non-IID ($\alpha \in \{0.5, 0.1\}$):** Cho thấy khoảng cách mất mát do phân mảnh dữ liệu và chi phí giao tiếp.
- **Hiện tượng Drift khi $E=5$ & Đánh đổi Pareto $\mu \in \{0, 0.001, 0.01, 0.5\}$:** Khi tăng local epochs lên $E=5$ ở $\alpha=0.1$, mỗi client tiến xa khỏi global optimum làm tăng mạnh `drift_l2`; `FedProx` ($\mu=0.001/0.01$) kéo ổn định quỹ đạo, còn $\mu=0.5$ khóa chặt tham số khiến học tập đóng băng (`drift_l2 -> ~0`).
![Phenomenon 1](figures/phenomenon_1_drift_and_fedprox_pareto.png)

### Vấn đề 3: Pha loãng Lớp Thiểu số (`Local-Global Class Gap`) & Hệ quả Ngược của `FedMedian` / `FedTrimmedAvg` / Class Weighting
- Dưới phân phối Non-IID nặng ($\alpha=0.1$), chỉ 1--2 client nắm đa số mẫu tấn công hiếm (`MITM`, `Fingerprinting`, `mitm`, `Web-based`), đạt recall cục bộ cao nhưng bị pha loãng khi gộp toàn cục.
- Khi thay `FedAvg` bằng các chiến lược kháng ngoại lai theo tọa độ (`FedMedian`, `FedTrimmedAvg` trên $K=7$ không có nút độc hại), chính tín hiệu cập nhật từ client chứa lớp thiểu số bị coi là ngoại lai và bị cắt bỏ!

#### Ví dụ định lượng Pha loãng Client (Worst Local–Global Class Gap Alerts):
| Scenario | Round | Dilution Case (`local_global_class_gap_report.json`) |
| :--- | :---: | :--- |
| `04_edge_fedavg_noniid_alpha01` | Round 12 | Client 0 (n_k/N=14.92%, Ransomware ratio=38.27%) achieved local Recall=99.51% while global Recall=0.00% (gap=99.51 pp). |
| `05_edge_fedavg_alpha01_e5_drift` | Round 12 | Client 0 (n_k/N=14.92%, Ransomware ratio=38.27%) achieved local Recall=98.54% while global Recall=0.00% (gap=98.54 pp). |
| `10_edge_fedmedian_k7_noniid_outlier_drop` | Round 12 | Client 4 (n_k/N=18.56%, Ransomware ratio=37.28%) achieved local Recall=99.60% while global Recall=0.00% (gap=99.60 pp). |
| `15_edge_scale_k25_partial_alpha01` | Round 12 | Client 8 (n_k/N=0.66%, Backdoor ratio=10.92%) achieved local Recall=100.00% while global Recall=0.00% (gap=100.00 pp). |
| `16_edge_scale_k25_full_alpha01` | Round 12 | Client 5 (n_k/N=1.06%, Backdoor ratio=8.16%) achieved local Recall=100.00% while global Recall=0.00% (gap=100.00 pp). |
| `17_ton_iot_fedavg_alpha01` | Round 10 | Client 3 (n_k/N=12.11%, dos ratio=78.22%) achieved local Recall=99.12% while global Recall=0.00% (gap=99.12 pp). |
| `19_ciciot2023_fedavg_alpha01` | Round 10 | Client 0 (n_k/N=22.64%, Benign ratio=94.80%) achieved local Recall=99.81% while global Recall=0.00% (gap=99.81 pp). |

![Phenomenon 2](figures/phenomenon_2_minority_dilution_and_robust_agg.png)

### Vấn đề 4 & 5: Bất đồng nhất Phần cứng (`E_k`, `cpu_limit`, `memory_limit`), Nghẽn Mạng & Tham gia Bán phần ($K=25$)
| Scenario | Model | Acc (%) | Macro-F1 (%) | Comp Max (s/rnd) | Net Wait (s/rnd) | Total Sim (s/rnd) | Soft OOM Alerts | Class-Gap Alerts |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `13_edge_hetero_unbalanced_resnet` | `tabular_resnet (FedAvg)` | 64.58 | 59.16 | 2.899 | 5.091 | 7.990 | 24 | 69 |
| `14_edge_hetero_mitigated_cnn1d_fedprox` | `tabular_cnn1d (FedProx)` | 44.08 | 33.11 | 5.958 | 1.655 | 7.612 | 24 | 125 |
| `15_edge_scale_k25_partial_alpha01` | `tabular_resnet (K=25, frac=0.24)` | 56.19 | 39.65 | 0.360 | 0.000 | 0.360 | 0 | 104 |
| `16_edge_scale_k25_full_alpha01` | `tabular_resnet (K=25, frac=1.0)` | 65.21 | 56.19 | 0.652 | 0.000 | 0.652 | 0 | 275 |

![Phenomenon 3](figures/phenomenon_3_hetero_straggler_and_partial_k25.png)

### Vấn đề 6: Tổng quát Đa Bộ Dữ liệu (`Edge-IIoTset`, `TON_IoT`, `CICIoT2023`) & Độ ổn định Đa Hạt giống (`Seeds 42, 123, 456`)
| Multi-Seed Scenario (Seeds 42, 123, 456) | Accuracy Mean ± Std | Macro-F1 Mean ± Std | Comm (MB) | Mean L2 Drift |
| :--- | :---: | :---: | :---: | :---: |
| `05_edge_fedavg_alpha01_e5_drift` | 65.84% ± 3.11% | **58.44% ± 4.59%** | 34.95 | 4.7650 |
| `06_edge_fedprox_alpha01_e5_mu001` | 67.01% ± 4.08% | **60.27% ± 4.61%** | 34.95 | 2.9475 |

![Phenomenon 4](figures/phenomenon_4_cross_dataset_and_multiseed.png)


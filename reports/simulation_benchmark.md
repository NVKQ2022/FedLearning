# FL-IoT-IDS Lightweight Simulation Benchmark

Dataset source: `edge_iiotset` | Engine: `Flower Ray VCE + FedScale timing/RSS watchdog`

## 1. Edge Client & Network Regimes (`K=5, T=5`)
| Scenario | Model | Acc (%) | Macro-F1 (%) | Comm (MB) | Sim Round (s) | Comp (s) | Net (s) | OOM Alerts | Class Gaps |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| cnn1d_clean | tabular_cnn1d | 51.83 | 37.25 | 4.57 | 0.603 | 0.603 | 0.000 | 0 | 37 |
| cnn1d_0.5mbit | tabular_cnn1d | 49.33 | 32.96 | 4.57 | 2.778 | 1.171 | 1.607 | 25 | 33 |
| resnet_clean | tabular_resnet | 65.50 | 55.74 | 14.55 | 0.260 | 0.260 | 0.000 | 0 | 35 |
| resnet_0.5mbit | tabular_resnet | 67.58 | 58.40 | 14.55 | 5.538 | 0.529 | 5.009 | 25 | 30 |
| resnet_5tier_edge | tabular_resnet | 67.97 | 61.24 | 14.55 | 5.450 | 0.611 | 5.055 | 15 | 22 |

## 2. Scalability Sweep (`K=10 -> 50`, `T=5`)
| Scenario | Active | Acc (%) | Macro-F1 (%) | Comm (MB) | FL Wall (s) | Sim Total (s) | Driver RSS (MB) | Worker Peak (MB) | Class Gaps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| K=10_frac=1.0 | 10 | 67.39 | 55.78 | 29.11 | 7.46 | 14.20 | 673.6 | 569.7 | 74 |
| K=25_frac=1.0 | 25 | 64.23 | 54.39 | 72.77 | 7.98 | 13.30 | 710.2 | 574.7 | 138 |
| K=50_frac=0.4 | 20 | 62.22 | 46.98 | 58.22 | 4.99 | 12.84 | 729.5 | 580.6 | 118 |
| K=50_frac=1.0 | 50 | 63.75 | 48.42 | 145.54 | 9.36 | 12.89 | 758.2 | 582.9 | 242 |

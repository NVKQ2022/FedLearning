# FL-IoT-IDS Pluggable Modules Showcase (`Edge-IIoTset` & `TON_IoT`)

| Case ID | Module | Dataset | Strategy | Acc (%) | Macro-F1 (%) | Eff Upload (MB) | Sim Rnd (s) | P95/Avg Ratio | Drop Ratio | Class Gaps |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `edge_baseline_noop` | Baseline (NoOp) | `edge_iiotset` | `fedavg` | 63.53 | **58.83** | 11.64 | 0.707 | 1.18 | 0.00 | 52 |
| `edge_comm_fp16` | Communication (FP16Compressor) | `edge_iiotset` | `fedavg` | 61.53 | **55.67** | 5.82 | 0.594 | 1.24 | 0.00 | 58 |
| `edge_comm_layer_quant` | Communication (LayerAdaptiveQuantizer) | `edge_iiotset` | `fedavg` | 61.37 | **56.08** | 5.95 | 0.608 | 1.24 | 0.00 | 55 |
| `edge_sys_deadline_drop` | Systems (DeadlineDropPolicy 4.5s) | `edge_iiotset` | `fedavg` | 57.74 | **49.69** | 11.64 | 12.817 | 2.58 | 0.40 | 78 |
| `edge_sec_signflip_fedavg` | Security (SignFlipAttack + FedAvg) | `edge_iiotset` | `fedavg` | 40.14 | **26.22** | 11.64 | 0.772 | 1.21 | 0.00 | 127 |
| `edge_sec_signflip_fedmedian` | Security (SignFlipAttack + FedMedian) | `edge_iiotset` | `fedmedian` | 62.41 | **55.22** | 11.64 | 0.738 | 1.19 | 0.00 | 54 |
| `edge_priv_gaussian_dp` | Privacy (GaussianDP) | `edge_iiotset` | `fedavg` | 41.83 | **29.80** | 11.64 | 0.802 | 1.20 | 0.00 | 120 |
| `edge_priv_adaptive_dp` | Privacy (AdaptiveGaussianClippingDP) | `edge_iiotset` | `fedavg` | 33.13 | **23.05** | 11.64 | 0.758 | 1.20 | 0.00 | 142 |
| `ton_baseline_noop` | Baseline (NoOp) | `ton_iot` | `fedavg` | 57.51 | **41.67** | 3.60 | 3.069 | 1.48 | 0.00 | 46 |
| `ton_comm_priv_combo` | Comm+Privacy (LayerQuant + AdaptiveDP) | `ton_iot` | `fedavg` | 12.25 | **4.51** | 1.83 | 3.088 | 1.48 | 0.00 | 96 |
| `ton_sec_signflip_fedmedian` | Security (SignFlipAttack + FedMedian) | `ton_iot` | `fedmedian` | 50.69 | **31.02** | 3.60 | 3.174 | 1.48 | 0.00 | 65 |

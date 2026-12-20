# FL-IoT-IDS Module Validation Suite (`Edge-IIoTset`, 60k, TabularResNet, K=5, T=8, Seed=42)

| Case ID | Suite | Strategy | Acc (%) | Macro-F1 (%) | Eff Upload (MB) | Sim Rnd (s) | Comp (s) | Net (s) | P95/Avg | Drop Ratio | Class Gaps |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `stat_dirichlet_01` | Statistical Partition | `fedavg` | 61.60 | **55.03** | 11.64 | 2.516 | 2.262 | 0.254 | 1.30 | 0.00 | 63 |
| `stat_iid_noop` | Statistical Partition | `fedavg` | 74.49 | **70.91** | 11.64 | 1.991 | 1.737 | 0.254 | 1.05 | 0.00 | 15 |
| `stat_labelshard_3cls` | Statistical Partition | `fedavg` | 51.95 | **42.32** | 11.64 | 2.688 | 2.433 | 0.254 | 1.30 | 0.00 | 59 |
| `strag_asym_noop` | Stragglers & Comm Rescue | `fedavg` | 62.91 | **57.10** | 11.64 | 32.151 | 25.842 | 6.309 | 2.68 | 0.00 | 57 |
| `strag_asym_deadline105_fp32` | Stragglers & Comm Rescue | `fedavg` | 57.42 | **49.44** | 11.64 | 32.215 | 25.906 | 6.309 | 2.67 | 0.40 | 70 |
| `strag_asym_deadline105_fp16` | Stragglers & Comm Rescue | `fedavg` | 57.41 | **49.18** | 5.82 | 28.760 | 25.565 | 3.194 | 2.69 | 0.40 | 76 |
| `strag_asym_deadline45_fp32` | Stragglers & Comm Rescue | `fedavg` | 57.82 | **49.80** | 11.64 | 32.707 | 26.399 | 6.309 | 2.66 | 0.40 | 75 |
| `sec_clean_fedavg` | Security Breakdown | `fedavg` | 61.60 | **55.03** | 11.64 | 2.516 | 2.262 | 0.254 | 1.30 | 0.00 | 63 |
| `sec_1of5_fedavg` | Security Breakdown | `fedavg` | 36.97 | **24.46** | 11.64 | 2.571 | 2.317 | 0.254 | 1.29 | 0.00 | 129 |
| `sec_1of5_fedmedian` | Security Breakdown | `fedmedian` | 59.64 | **47.69** | 11.64 | 2.692 | 2.437 | 0.254 | 1.38 | 0.00 | 60 |
| `sec_1of5_fedtrimmed` | Security Breakdown | `fedtrimmedmean` | 60.93 | **52.63** | 11.64 | 2.583 | 2.329 | 0.254 | 1.41 | 0.00 | 61 |
| `sec_3of5_fedmedian` | Security Breakdown | `fedmedian` | 6.87 | **1.71** | 11.64 | 2.547 | 2.293 | 0.254 | 1.27 | 0.00 | 166 |
| `priv_noop` | Privacy Tradeoff | `fedavg` | 61.60 | **55.03** | 11.64 | 2.516 | 2.262 | 0.254 | 1.30 | 0.00 | 63 |
| `priv_gauss_0005` | Privacy Tradeoff | `fedavg` | 54.84 | **45.55** | 11.64 | 2.587 | 2.333 | 0.254 | 1.30 | 0.00 | 86 |
| `priv_gauss_001` | Privacy Tradeoff | `fedavg` | 52.42 | **44.50** | 11.64 | 2.489 | 2.234 | 0.254 | 1.29 | 0.00 | 93 |
| `priv_agc_0005` | Privacy Tradeoff | `fedavg` | 54.56 | **46.00** | 11.64 | 2.575 | 2.321 | 0.254 | 1.28 | 0.00 | 88 |
| `priv_agc_001` | Privacy Tradeoff | `fedavg` | 53.19 | **43.49** | 11.64 | 2.484 | 2.230 | 0.254 | 1.30 | 0.00 | 85 |
| `priv_layerquant_agc001` | Privacy Tradeoff | `fedavg` | 50.75 | **41.92** | 5.95 | 2.494 | 2.359 | 0.135 | 1.32 | 0.00 | 84 |

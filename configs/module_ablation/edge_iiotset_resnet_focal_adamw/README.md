# Uniform Per-Module Ablation Configs (`22` YAMLs)

Tất cả 22 file giữ **đồng nhất tuyệt đối** nền chung (`edge_iiotset` full, `tabular_resnet`, `focal_loss`, `adamw`, `FedAvg`, `K=5`, `T=8`, `E=2`, `seed=42`, `Dirichlet α=0.5` cho M2–M6) — **mỗi lần chỉ đổi đúng 1 biến duy nhất** để so sánh công bằng từng phương pháp bên trong từng mô-đun:

- **Module 1 (`m1_01`–`m1_05`):** `iid`, `dirichlet α=1.0`, `α=0.5`, `α=0.1`, `label_shard m=3`.
- **Module 2 (`m2_01`–`m2_03`):** `homogeneous`, `heterogeneous_5tier`, `heterogeneous_5tier + FedProx (μ=0.05)`.
- **Module 3 (`m3_01`–`m3_03`, `@ 0.5 Mbps`):** `none (FP32)`, `fp16`, `layer_adaptive (min_fp16_size=16)`.
- **Module 4 (`m4_01`–`m4_03`):** `none (NoOp)`, `deadline_drop (10.0s)` *(trên Het. 5-Tier)*, `partial_participation (fraction_fit=0.6)` *(trên homogeneous)*.
- **Module 5 (`m5_01`–`m5_05`):** `clean FedAvg`, `1/5 SignFlip + FedAvg`, `1/5 + FedMedian`, `1/5 + FedTrimmedAvg (0.2)`, `3/5 + FedMedian (> K/2)`.
- **Module 6 (`m6_01`–`m6_03`):** `none (NoOp)`, `gaussian_dp (σ=0.01)`, `adaptive_gaussian_dp (σ=0.01)`.

Chạy nhanh 1 file bất kỳ:
```bash
venv/bin/python -m src.federated.experiment_runner \
  --config configs/module_ablation/edge_iiotset_resnet_focal_adamw/m1_01_iid.yaml \
  --data-path datasets/Edge-IIoTset/ML-EdgeIIoT-dataset.csv \
  --output-root scenarios/module_ablation/edge_iiotset_resnet_focal_adamw
```

# Uniform Per-Module Ablation Configs — `ton_iot_cnn1d_focal_adamw` (`22` YAMLs)

Tất cả 22 file giữ **đồng nhất tuyệt đối** nền chung (`ton_iot` full `211,043` dòng, `tabular_cnn1d`, `focal_loss`, `adamw`, `FedAvg`, `K=5`, `T=8`, `E=2`, `seed=42`, `Dirichlet α=0.5` cho M2–M6).
- `m4_02_deadline_drop_auto.yaml` dùng `deadline_sec: 42.0` (canh theo `client_time_avg≈29.5s`, `max≈55–63s` đo từ `m2_02`).
- 4 file trùng baseline `α=0.5` (`m1_03`, `m2_01`, `m5_01`, `m6_01`) và `m4_01` (`== m2_02`) được tái sử dụng khi gom báo cáo.

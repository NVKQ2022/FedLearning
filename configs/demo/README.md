# Fast Demo YAML Scenarios (`configs/demo/`)

Bộ 6 kịch bản nhẹ (`sample_size: 10000`, `K=5`, `T=4`, `E=1`) để chạy demo trực tiếp trên **Web UI** (`Run / YAML Studio`) hoặc **CLI**, mỗi kịch bản đại diện cho đúng 1 mô-đun:

| File | Mô-đun | Dataset / Model | Điểm nhấn demo |
| :--- | :--- | :--- | :--- |
| `01_demo_noniid_class_gap.yaml` | M1 | Edge-IIoTset / ResNet | `Dirichlet α=0.1` tạo lệch nhãn & cảnh báo `Class Gap` |
| `02_demo_systems_het_fedprox.yaml` | M2 | Edge-IIoTset / ResNet | Hồ sơ 5 tầng (`SimC`, `P95/Avg`, `OOM`) + `FedProx μ=0.05` |
| `03_demo_comm_layer_adaptive.yaml` | M3 | Edge-IIoTset / ResNet | Nén `LayerAdaptive` ở băng thông `0.5 Mbps` (`~49%` giảm Upload) |
| `04_demo_straggler_deadline_drop.yaml` | M4 | TON_IoT / 1D-CNN | `DeadlineDrop` (`4.0s`) loại nút chậm |
| `05_demo_security_signflip_fedmedian.yaml` | M5 | Edge-IIoTset / ResNet | Tấn công `SignFlip` (`client 1`) + phòng thủ `FedMedian` |
| `06_demo_privacy_agc_dp.yaml` | M6 | TON_IoT / 1D-CNN | `AGC-DP` (`σ=0.01`, ngưỡng cắt trượt `C_t`) |

Chạy nhanh qua CLI:
```bash
./venv/bin/python -m src.federated.experiment_runner \
  --config configs/demo/03_demo_comm_layer_adaptive.yaml \
  --data-path datasets/Edge-IIoTset/ML-EdgeIIoT-dataset.csv \
  --execution-mode simulation
```

Hoặc mở Web UI bằng `./run_webui.sh` → chọn tab **Run / YAML Studio** → chọn preset `demo/...` (có thể tick **Synthetic demo** nếu muốn chạy cực nhanh không cần đọc CSV).

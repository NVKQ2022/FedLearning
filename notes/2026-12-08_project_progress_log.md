# 📅 Nhật ký Tiến độ Dự án Tổng hợp (Cập nhật 08/12/2026)

> **Cập nhật:** 08/12/2026 (bản thay thế và nối tiếp nhật ký ngày 22/11/2026)  
> **Đề tài:** *Xây dựng và đánh giá Prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu Non-IID*  
> **Sinh viên:** Nguyễn Việt Kỳ Quân — 23521267  
> **Cán bộ hướng dẫn:** PGS. TS. Lê Trung Quân  
> **Đơn vị:** Khoa Mạng máy tính và Truyền thông, Trường ĐH Công nghệ Thông tin (ĐHQG-HCM)  
> **Mốc thời gian Đề cương:** 15/09/2026 – 17/12/2026

---

## 📌 Tổng quan Trạng thái Hiện tại (Snapshot 08/12/2026)

* **Tổng số kịch bản thực nghiệm hoàn chỉnh:** **44 kịch bản đối chứng** trong `scenarios/` (phân rã không trùng lặp: **2 Centralized E1** [`balanced` & `unweighted`] + **4 Local-Only E0** + **38 Flower gRPC E2–E6**).
* **Tập dữ liệu & Chia Leakage-Free:** Benchmark **CICIoT2023** (`5,116,391` network flows, `39` đặc trưng, `8` lớp; tỷ lệ lệch `DDoS / Brute-force = 147.11:1`), chia cố định **60% Train Pool (`3,069,833`) / 10% Server Val (`511,640`) / 30% Global Holdout Test (`1,534,918`)**, fit `log1p + RobustScaler` duy nhất trên Train Pool.
* **Kiến trúc Mô hình & Tài nguyên Đo kiểm Thực tế:** `TabularIoTMLPModel` (`39 -> 128 -> 64 -> 8`, cố ý bỏ BatchNorm) chỉ có **13,896 tham số** (`54.28 KB` FP32, `57,058 bytes` `.npz`); suy luận **1 luồng CPU** trên Linux x86\_64 (`Intel Core i7-13700H`, PyTorch `2.14.0+cpu`) đạt **15.95 µs/flow** (`62,102.9 flows/s` ở $B=1$, `2.05M flows/s` ở $B=64$), Peak RSS suy luận `360.36 MB`, huấn luyện client `500.66 - 541.39 MB`.
* **Kiểm thử Tự động (`pytest -v`):** **42/42 unit tests đạt** (sau khi bổ sung timeout và fallback bind probe cho `is_port_in_use()` trong `src/federated/grpc_runner.py`).
* **Sản phẩm Đầu ra Đã Hoàn thiện & Biên dịch Sạch:**
  - **Báo cáo Khóa luận (`thesis_report/main.pdf`):** **38 trang** (`2.10 MB`), 5 chương + 3 phụ lục + 17 hình vẽ (gồm cả `cm_e1_unweighted.png`), biên dịch qua `./build_report.sh` với **0 lỗi** và **0 `Overfull \hbox`/`\vbox`**.
  - **Slide Tổng hợp (`thesis_slides/slides.pdf`):** **13 trang** tỷ lệ 16:9 (`1.99 MB`), biên dịch qua `./thesis_slides/build.sh` với **0 lỗi**, **0 `Overfull`**, văn phong chừng mực, bám sát số liệu JSON.

---

## ⏳ Tiến trình Thực hiện từ 27/09/2026 đến 08/12/2026

```text
[27/09–05/10] ──► [05/10–30/10] ──► [07/11–22/11] ──► [01/12–03/12] ──► [05/12–08/12]
  Khởi tạo &       Flower gRPC &    Ma trận 39 KB,    Local-Only (4),    Slide 13 trang,
  Pipeline sạch    E1 Balanced      Scalability K=10  CPU/RAM & Timing   E1 Unweighted (44 KB)
                                                                         & Chỉnh văn phong
```

*(Chi tiết các Giai đoạn 1–5 đến ngày 22/11/2026 xem thêm tại [`2026-11-22_project_progress_log.md`](file:///home/quan/projects/FedLearning/notes/2026-11-22_project_progress_log.md). Dưới đây là các giai đoạn bổ sung mới nhất từ ngày 01/12/2026 đến 08/12/2026.)*

### Giai đoạn 6: Đo kiểm Thời gian Hệ thống & Tài nguyên CPU/RAM Biên (01/12/2026 — `f0e8280`, `2ce1648`)
* **Đo kiểm CPU & RAM đơn luồng cô lập (`scripts/benchmark_edge_resources.py` $\to$ `reports/edge_resource_benchmark.json`):**
  - Đo suy luận ở `B=1` (`15.95 µs/flow`, `P95=18.18 µs`, `62,102.9 flows/s`), `B=64` (`0.0311 ms/batch`, `2.05M flows/s`), `B=1024` (`0.2560 ms/batch`, `3.99M flows/s`).
  - Đo Peak RSS tiến trình huấn luyện client với `torch.set_num_threads(1)`: `540.86 MB` (`FedAvg K=5`), `541.39 MB` (`FedProx K=5`, tăng `+0.53 MB`), `516.95 MB` (`K=7`), `500.66 MB` (`K=10`).
* **Trích xuất Bảng Thời gian Thực thi & Hiệu ứng Straggler:**
  - Tổng hợp `round_duration_sec` và `train_time_sec` từ 38 kịch bản gRPC: tổng wall-clock 10 rounds nằm trong khoảng `1,620.0s – 2,878.2s` (`27.0 – 48.0 phút`).
  - Lượng hóa chi phí tính toán của proximal term (`+20.9% – 64.3%`) và hiệu ứng Straggler ở $\alpha=0.1$ (`2.13x` tại $K=5$ và `2.64x` tại $K=10$).
* **Đồng bộ số liệu E2 vào báo cáo:** Cập nhật chuẩn xác `E2 FedAvg (IID)` = `84.52%` Accuracy, `67.75%` Macro-F1, `Web-based 0.85%` Recall, `Brute-force 20.75%` Recall.

### Giai đoạn 7: Đối chứng Thực nghiệm Local-Only Baselines (01/12/2026 – 03/12/2026 — `fa8c600`, `636d554`, `5f65d75`)
* Xây dựng [`notebooks/local_only_baseline.ipynb`](file:///home/quan/projects/FedLearning/notebooks/local_only_baseline.ipynb) và chạy đủ **4 kịch bản Local-Only** (`IID`, Dirichlet $\alpha \in \{1.0, 0.5, 0.1\}$, $K=5$, 20 epochs, unweighted `MultiClassFocalLoss` $\gamma=2.0$).
* Tạo [`scripts/generate_local_only_comparison.py`](file:///home/quan/projects/FedLearning/scripts/generate_local_only_comparison.py) xuất biểu đồ [`local_only_vs_fl_comparison.png`](file:///home/quan/projects/FedLearning/thesis_report/figures/local_only_vs_fl_comparison.png).
* **Kết quả đối chứng ở $\alpha=0.1$:**
  - Local-Only đạt trung bình `94.85% +- 3.89%` trên Local Test 20% (*Local Personalization Illusion*), nhưng khi đánh giá trên Global Holdout 30% tụt xuống **`26.88% +- 5.25%` Macro-F1** (`41.06% +- 11.52%` Acc) — thấp hơn FL (`FedProx mu=0.001`: `57.42%`) tới `30.54%` điểm phần trăm.
  - Phân tích vi mô `C0`–`C4`: `Client 4` (`3,565` mẫu train = `0.17%` toàn mạng) tự học đạt `95.61%` `Web-based` Recall nhưng bị `Client 1` (`1,157,111` mẫu = `53.85%` trọng số $n_k/N$) lấn át về `0.00%` sau FedAvg aggregation.

### Giai đoạn 8: Xây dựng Slide, Chạy Đối chứng `E1_unweighted`, Chuẩn hóa Văn phong & Kiểm thử Toàn diện (05/12/2026 – 08/12/2026 — `597fc3c`, `8567d6d`, `9c5547a`, và bản local hiện tại)
* **Thiết kế bộ Slide Beamer 16:9 (`thesis_slides/slides.pdf`, 13 trang):**
  - Viết [`scripts/generate_slide_charts.py`](file:///home/quan/projects/FedLearning/scripts/generate_slide_charts.py) tạo 2 biểu đồ [`slides_data_skew.png`](file:///home/quan/projects/FedLearning/thesis_slides/figures/slides_data_skew.png) và [`slides_scalability_timing.png`](file:///home/quan/projects/FedLearning/thesis_slides/figures/slides_scalability_timing.png).
* **Chạy bổ sung kịch bản đối chứng công bằng `centralized_e1_unweighted` (`9c5547a`):**
  - Thêm công tắc `USE_CLASS_WEIGHTS = False` trong [`centralized_training_pipeline.ipynb`](file:///home/quan/projects/FedLearning/notebooks/centralized_training_pipeline.ipynb) (khóa cả `class_weight_strategy="none"` và `use_class_weights=False`), train đủ 12 epochs trên Colab (`3,106.42s`).
  - Kết quả trên Global Holdout: **`84.60%` Accuracy**, **`68.13%` Macro-F1**, `Web-based Recall = 2.15%` (Precision `82.05%`), `Brute-force Recall = 21.20%` (Precision `92.23%`, F1 `34.48%`).
  - Tách bạch rõ 2 tầng suy giảm của `Web-based` Recall: *mất cân bằng khi bỏ class weights* (`52.41% -> 2.15%`) và *suy giảm bổ sung khi phân tán & gộp $n_k/N$* (`2.15% -> 0.85%` ở IID $K=5$, `0.39%` ở $K=10$, `0.00%` ở $\alpha=0.1$).
* **Hiệu chỉnh văn phong học thuật & sửa lỗi kỹ thuật:**
  - Hạ tông các diễn đạt quá mạnh (*over-claiming*) trong toàn bộ báo cáo và slide; tách rõ phần đề xuất `Decoupled FL (FedPer/FedRep)` là giả thuyết hướng mở rộng chưa kiểm chứng thực nghiệm.
  - Tường minh phép cộng `2 (E1) + 4 (Local-Only) + 38 (gRPC E2-E6) = 44` kịch bản; chỉnh mốc tổng quan tài liệu từ `2022–2026` sang `2022–2025`.
  - Đồng bộ lại [`README.md`](file:///home/quan/projects/FedLearning/README.md) và [`docs/thesis_proposal_alignment.md`](file:///home/quan/projects/FedLearning/docs/thesis_proposal_alignment.md) cho khớp 100% cấu trúc mã nguồn và số liệu hiện tại.
  - Bổ sung timeout + fallback bind probe vào `is_port_in_use()` trong [`src/federated/grpc_runner.py`](file:///home/quan/projects/FedLearning/src/federated/grpc_runner.py), đưa kết quả `pytest -v` lên **42/42 tests PASS**.

---

## 📊 Ma trận Tổng hợp 44 Kịch bản Thực nghiệm

| Nhóm | Số KB | Phân phối dữ liệu | Thuật toán & Loss Function | Quy mô ($K$) | Vai trò thực nghiệm |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **E0** | 4 | IID, $\alpha \in \{1.0, 0.5, 0.1\}$ | Local-Only (20 epochs, Unweighted Focal, `0` Comm) | $K=5$ | Đo giới hạn tự học đơn lẻ & hiện tượng *Local Illusion* |
| **E1** | 2 | Tập trung (`3.07M` train) | MLP + Focal (`balanced` & `unweighted`) | Server | Đo năng lực lớp hiếm (`52.41%`/`53.36%`) & cận trên đối xứng (`84.60%` Acc / `68.13%` F1) |
| **E2** | 5 | Stratified IID | FedAvg & FedProx ($\mu \in \{0.001..0.05\}$, Unweighted Focal) | $K=5$ | Baseline FL (`84.52%` Acc / `67.75%` F1) & kiểm tra $\mu$ ở IID |
| **E3** | 13 | Dirichlet $\alpha=1.0$ | FedAvg ($K=5$) & FedProx ($\mu \in \{0.001..0.05\}$) | $K=5,7,10$ | Đánh giá Non-IID nhẹ & độ ổn định mở rộng ngang |
| **E4** | 5 | Dirichlet $\alpha=0.5$ | FedAvg & FedProx ($\mu \in \{0.001..0.05\}$) | $K=5$ | Đo ngưỡng bắt đầu suy giảm rõ (`64.73%` F1 ở FedAvg) |
| **E5** | 13 | Dirichlet $\alpha=0.1$ | FedAvg ($K=5$) & FedProx ($\mu \in \{0.001..0.05\}$) | $K=5,7,10$ | Non-IID khắc nghiệt (`57.42%` F1 tại $\mu=0.001$; *Dilution Barrier* ở $K \ge 7$) |
| **E6** | 2 | Stratified IID | FedAvg | $K=7,10$ | Kiểm chứng chi phí truyền thông tuyến tính & tải CPU/RAM |
| **Tổng** | **44** | **Đồng nhất 30% Holdout (`1.53M`)** | **Unweighted Focal ($\gamma=2.0$) + 1 E1 Balanced** | **$K \in \{5,7,10\}$** | **Bộ số liệu thực nghiệm đồng bộ hoàn chỉnh** |

---

## ⚠️ Lưu ý khi Dùng các Ghi chú Cũ trong `notes/`

Các tệp ghi chú viết từ cuối tháng 10/2026 (`01_thesis_positioning...`, `02_scientific_merits...`, `03_system_vulnerabilities...`, `04_defense_strategy...`, `05_scientific_value_roadmap...`) và bản log `2026-11-22` vẫn hữu ích về mặt **chiến lược phản biện và khung lập luận**, nhưng chứa một số con số/lối diễn đạt trước đợt đồng bộ cuối (`14,088` tham số, `68.00%`/`1.66%` E2, `39` kịch bản, đường dẫn cũ `strategies.py`, văn phong nhấn mạnh mạnh).

> **Nguyên tắc khi chuẩn bị bảo vệ:** Luôn lấy số liệu, bảng biểu và cách diễn đạt chuẩn hóa từ [`thesis_report/main.pdf`](file:///home/quan/projects/FedLearning/thesis_report/main.pdf) và [`thesis_slides/slides.pdf`](file:///home/quan/projects/FedLearning/thesis_slides/slides.pdf).

---

## 🎯 Việc Còn lại Trước Mốc 17/12/2026

1. **Commit & Push** bản cập nhật báo cáo, slide, `src/federated/grpc_runner.py`, `README.md` và nhật ký tiến độ này lên `origin/main` trên GitHub.
2. **Gửi [`main.pdf`](file:///home/quan/projects/FedLearning/thesis_report/main.pdf) & [`slides.pdf`](file:///home/quan/projects/FedLearning/thesis_slides/slides.pdf) cho CBHD** (PGS. TS. Lê Trung Quân) rà soát và chốt nộp.
3. **Chuẩn bị buổi bảo vệ:** Luyện thuyết trình 13 slide (10–12 phút), diễn tập demo ngắn (`pytest -v` 42/42, `benchmark_edge_resources.py`, cấu trúc log JSON trong `scenarios/`) và ôn phần giải thích hai tầng suy giảm `E1_balanced -> E1_unweighted -> E2`.

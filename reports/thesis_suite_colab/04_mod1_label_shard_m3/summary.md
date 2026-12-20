# 📊 Báo cáo Thực nghiệm Kịch bản: `04_mod1_label_shard_m3`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `04_mod1_label_shard_m3` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **3.04** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **57.85%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **45.21%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **53.16%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **50.97%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **50.31%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **80.66%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **0.00%** | Thách thức do mất cân bằng / Non-IID |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 23.54% | 5.93% | 9.48% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 60.16% | 45.12% | 51.57% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 96.51% | 100.00% | 98.22% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 97.96% | 23.37% | 37.73% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 0.00% | 0.00% | 0.00% | 200 |
| **MITM** | Thiểu số (Minority) | 43.36% | 80.66% | 56.40% | 243 |
| **Normal** | Đa số / Chuẩn | 72.71% | 95.25% | 82.47% | 4,860 |
| **Password** | Đa số / Chuẩn | 22.28% | 22.07% | 22.18% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 34.37% | 96.08% | 50.63% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 42.22% | 3.48% | 6.43% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 3.69% | 0.44% | 0.78% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 46.95% | 78.97% | 58.89% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 93.86% | 53.90% | 68.47% | 2,015 |
| **XSS** | Đa số / Chuẩn | 26.94% | 49.45% | 34.88% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **56**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

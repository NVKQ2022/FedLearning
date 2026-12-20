# 📊 Báo cáo Thực nghiệm Kịch bản: `15_mod6_privacy_gaussian_dp`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `15_mod6_privacy_gaussian_dp` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **4.75** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **65.00%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **52.82%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **59.90%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **62.95%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **55.27%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **27.16%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **16.00%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 0.00% | 0.00% | 0.00% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 56.92% | 65.01% | 60.70% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 96.51% | 100.00% | 98.22% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 34.08% | 100.00% | 50.83% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 78.05% | 16.00% | 26.56% | 200 |
| **MITM** | Thiểu số (Minority) | 100.00% | 27.16% | 42.72% | 243 |
| **Normal** | Đa số / Chuẩn | 72.58% | 95.25% | 82.38% | 4,860 |
| **Password** | Đa số / Chuẩn | 82.67% | 26.98% | 40.68% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 0.00% | 0.00% | 0.00% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 41.38% | 19.54% | 26.55% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 43.34% | 90.98% | 58.71% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 84.38% | 39.44% | 53.75% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 83.61% | 86.35% | 84.96% | 2,015 |
| **XSS** | Đa số / Chuẩn | 70.77% | 62.39% | 66.31% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **125**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

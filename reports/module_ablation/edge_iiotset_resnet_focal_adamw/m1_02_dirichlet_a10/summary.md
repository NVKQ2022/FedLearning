# 📊 Báo cáo Thực nghiệm Kịch bản: `m1_02_dirichlet_a10`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `m1_02_dirichlet_a10` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **3.42** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **75.62%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **71.72%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **74.96%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **77.20%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **74.78%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **100.00%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **69.00%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 43.08% | 49.63% | 46.13% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 63.39% | 85.18% | 72.69% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 99.75% | 99.40% | 99.57% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 41.22% | 100.00% | 58.38% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 78.41% | 69.00% | 73.40% | 200 |
| **MITM** | Thiểu số (Minority) | 48.70% | 100.00% | 65.50% | 243 |
| **Normal** | Đa số / Chuẩn | 99.98% | 84.67% | 91.69% | 4,860 |
| **Password** | Đa số / Chuẩn | 97.40% | 56.16% | 71.24% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 87.28% | 52.48% | 65.55% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 73.04% | 10.66% | 18.61% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 61.39% | 89.23% | 72.74% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 89.69% | 55.06% | 68.24% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 98.52% | 89.23% | 93.65% | 2,015 |
| **XSS** | Đa số / Chuẩn | 76.21% | 80.95% | 78.50% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **16**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

# 📊 Báo cáo Thực nghiệm Kịch bản: `m1_04_dirichlet_a01`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `m1_04_dirichlet_a01` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **3.94** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **68.35%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **55.91%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **62.56%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **60.91%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **63.55%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **25.51%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **95.00%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 33.91% | 3.83% | 6.88% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 63.67% | 85.98% | 73.17% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 99.89% | 98.55% | 99.21% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 41.56% | 100.00% | 58.71% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 18.23% | 95.00% | 30.60% | 200 |
| **MITM** | Thiểu số (Minority) | 100.00% | 25.51% | 40.66% | 243 |
| **Normal** | Đa số / Chuẩn | 71.30% | 95.53% | 81.66% | 4,860 |
| **Password** | Đa số / Chuẩn | 65.33% | 47.35% | 54.90% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 99.23% | 44.99% | 61.91% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 0.00% | 0.00% | 0.00% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 75.60% | 81.28% | 78.34% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 0.00% | 0.00% | 0.00% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 99.26% | 86.25% | 92.30% | 2,015 |
| **XSS** | Đa số / Chuẩn | 45.65% | 89.00% | 60.35% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **49**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

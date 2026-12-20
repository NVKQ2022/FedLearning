# 📊 Báo cáo Thực nghiệm Kịch bản: `07_mod3_comm_fp16`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `07_mod3_comm_fp16` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **3.58** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **73.97%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **68.19%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **71.63%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **82.30%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **67.69%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **37.45%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **56.50%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 87.67% | 3.14% | 6.06% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 99.35% | 51.04% | 67.44% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 98.70% | 99.82% | 99.26% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 41.21% | 100.00% | 58.37% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 92.62% | 56.50% | 70.19% | 200 |
| **MITM** | Thiểu số (Minority) | 100.00% | 37.45% | 54.49% | 243 |
| **Normal** | Đa số / Chuẩn | 73.72% | 95.25% | 83.11% | 4,860 |
| **Password** | Đa số / Chuẩn | 70.21% | 75.03% | 72.54% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 99.23% | 45.08% | 62.00% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 49.03% | 25.45% | 33.50% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 51.41% | 91.80% | 65.91% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 95.20% | 65.73% | 77.76% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 98.94% | 88.04% | 93.17% | 2,015 |
| **XSS** | Đa số / Chuẩn | 77.23% | 81.00% | 79.07% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **19**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

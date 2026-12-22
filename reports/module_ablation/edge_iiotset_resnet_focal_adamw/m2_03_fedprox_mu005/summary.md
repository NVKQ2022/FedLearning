# 📊 Báo cáo Thực nghiệm Kịch bản: `m2_03_fedprox_mu005`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `m2_03_fedprox_mu005` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `edge_iiotset` / `tabular_resnet` | Tập dữ liệu & backbone PyTorch (15 lớp) |
| **Chiến lược FL (Strategy)** | `FEDPROX` (mu=0.05) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **23.32 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **0.94** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **71.41%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **64.38%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **68.57%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **73.09%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **64.19%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **28.40%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **52.00%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 0.00% | 0.00% | 0.00% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 61.32% | 70.41% | 65.55% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 98.70% | 100.00% | 99.35% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 40.76% | 100.00% | 57.91% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 100.00% | 52.00% | 68.42% | 200 |
| **MITM** | Thiểu số (Minority) | 100.00% | 28.40% | 44.23% | 243 |
| **Normal** | Đa số / Chuẩn | 72.71% | 95.25% | 82.47% | 4,860 |
| **Password** | Đa số / Chuẩn | 54.48% | 57.26% | 55.83% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 98.80% | 45.08% | 61.92% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 42.48% | 21.97% | 28.96% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 60.25% | 81.52% | 69.29% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 92.87% | 49.46% | 64.55% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 99.08% | 85.71% | 91.91% | 2,015 |
| **XSS** | Đa số / Chuẩn | 74.93% | 75.82% | 75.37% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **33**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

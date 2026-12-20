# 📊 Báo cáo Thực nghiệm Kịch bản: `17_cross_dataset_ton_iot`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `17_cross_dataset_ton_iot` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `ton_iot` / `tabular_cnn1d` | Tập dữ liệu & backbone PyTorch (10 lớp) |
| **Chiến lược FL (Strategy)** | `FEDAVG` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **7.21 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **2.69** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **76.31%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **69.43%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **77.01%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **72.34%** | Độ chuẩn xác trung bình trên 10 lớp |
| **Macro-Recall** | **72.69%** | Tỷ lệ nhận diện trung bình trên 10 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `ton_iot`: mitm.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **mitm** | 0.50% | **45.45%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **backdoor** | Đa số / Chuẩn | 66.77% | 99.20% | 79.81% | 4,000 |
| **ddos** | Đa số / Chuẩn | 80.21% | 74.98% | 77.50% | 4,000 |
| **dos** | Đa số / Chuẩn | 95.04% | 86.62% | 90.64% | 4,000 |
| **injection** | Đa số / Chuẩn | 88.69% | 57.23% | 69.56% | 4,000 |
| **mitm** | Thiểu số (Minority) | 6.05% | 45.45% | 10.68% | 209 |
| **normal** | Đa số / Chuẩn | 90.76% | 80.97% | 85.59% | 10,000 |
| **password** | Đa số / Chuẩn | 59.11% | 73.83% | 65.65% | 4,000 |
| **ransomware** | Đa số / Chuẩn | 71.92% | 98.47% | 83.13% | 4,000 |
| **scanning** | Đa số / Chuẩn | 83.75% | 61.35% | 70.82% | 4,000 |
| **xss** | Đa số / Chuẩn | 81.13% | 48.80% | 60.94% | 4,000 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **25**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

# 📊 Báo cáo Thực nghiệm Kịch bản: `m5_04_signflip_1of5_fedtrimmed`

## 1. Thông số Cấu hình Thực nghiệm
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `m5_04_signflip_1of5_fedtrimmed` | Tên định danh kịch bản thực nghiệm |
| **Bộ dữ liệu & Mô hình** | `ton_iot` / `tabular_cnn1d` | Tập dữ liệu & backbone PyTorch (10 lớp) |
| **Chiến lược FL (Strategy)** | `FEDTRIMMEDMEAN` (mu=0.0) | Thuật toán tổng hợp tham số tại Server |
| **Phân vùng dữ liệu (Partition)** | `iid` (alpha=0.5) | Mức độ dị biệt Non-IID giữa các Client |
| **Số lượng Edge Clients (K)** | `5` clients | Số trạm mạng IoT biên tham gia huấn luyện |
| **Số vòng giao tiếp (Rounds)** | `8` rounds (Epochs cục bộ: `2`) | Tổng chu kỳ huấn luyện liên đoàn |
| **Chi phí truyền thông (Comm Cost)** | **7.21 MB** | Tổng lưu lượng mạng tải lên/tải xuống |
| **Độ trôi dạt tham số (Client Drift)** | **2.68** | Độ lệch chuẩn Euclidean ||w_local - w_global||_2 |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **89.81%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **80.11%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **89.69%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **81.10%** | Độ chuẩn xác trung bình trên 10 lớp |
| **Macro-Recall** | **80.24%** | Tỷ lệ nhận diện trung bình trên 10 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `ton_iot`: mitm.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **mitm** | 0.50% | **0.00%** | Thách thức do mất cân bằng / Non-IID |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **backdoor** | Đa số / Chuẩn | 89.27% | 99.20% | 93.97% | 4,000 |
| **ddos** | Đa số / Chuẩn | 95.27% | 82.65% | 88.51% | 4,000 |
| **dos** | Đa số / Chuẩn | 97.38% | 96.55% | 96.96% | 4,000 |
| **injection** | Đa số / Chuẩn | 76.73% | 91.27% | 83.38% | 4,000 |
| **mitm** | Thiểu số (Minority) | 0.00% | 0.00% | 0.00% | 209 |
| **normal** | Đa số / Chuẩn | 96.80% | 96.91% | 96.86% | 10,000 |
| **password** | Đa số / Chuẩn | 94.48% | 78.75% | 85.90% | 4,000 |
| **ransomware** | Đa số / Chuẩn | 94.30% | 93.12% | 93.71% | 4,000 |
| **scanning** | Đa số / Chuẩn | 97.91% | 72.47% | 83.29% | 4,000 |
| **xss** | Đa số / Chuẩn | 68.84% | 91.45% | 78.55% | 4,000 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

## 6. Chẩn đoán Chênh lệch Lớp Local–Global
- Tổng số cảnh báo pha loãng lớp thiểu số: **24**
- Chi tiết: [local_global_class_gap_report.md](local_global_class_gap_report.md)

# 📊 Báo cáo Thực nghiệm Kịch bản: `00_centralized_upper_bound`

## 1. Thông số Cấu hình Thực nghiệm (Centralized Upper Bound)
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `00_centralized_upper_bound` | Scenario E1: Ngưỡng trần hiệu năng tập trung |
| **Bộ dữ liệu** | `edge_iiotset` (15 classes) | Tập dữ liệu kiểm thử IDS |
| **Kiến trúc mô hình** | `tabular_resnet` | Backbone PyTorch theo cấu hình |
| **Số lượng Node/Client** | `1 Central Server` | Không phân mảnh dữ liệu (Không có phân vùng Client) |
| **Số Epoch huấn luyện** | `12 Epochs` | Huấn luyện tập trung với Early Stopping |
| **Chi phí truyền thông** | **0.00 MB** | Không phát sinh giao tiếp mạng phân tán |
| **Độ trôi dạt tham số** | **0.00** | Không có hiện tượng trôi dạt tham số (Client Drift) |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa |
| :--- | :---: | :--- |
| **Test Accuracy** | **84.78%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **79.93%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **84.73%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **80.21%** | Độ chuẩn xác trung bình trên 15 lớp |
| **Macro-Recall** | **83.06%** | Tỷ lệ nhận diện trung bình trên 15 lớp |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Theo dõi các lớp thiểu số trên bộ dữ liệu `edge_iiotset`: MITM, Fingerprinting.

| Lớp tấn công thiểu số | Tỷ trọng kiểm định | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **MITM** | 0.77% | **100.00%** | Phát hiện tốt |
| **Fingerprinting** | 0.63% | **75.50%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Backdoor** | Đa số / Chuẩn | 71.63% | 61.16% | 65.98% | 2,039 |
| **DDoS_HTTP** | Đa số / Chuẩn | 71.51% | 86.98% | 78.49% | 2,112 |
| **DDoS_ICMP** | Đa số / Chuẩn | 99.89% | 97.59% | 98.73% | 2,818 |
| **DDoS_TCP** | Đa số / Chuẩn | 70.13% | 100.00% | 82.45% | 2,050 |
| **DDoS_UDP** | Đa số / Chuẩn | 99.97% | 100.00% | 99.98% | 2,900 |
| **Fingerprinting** | Thiểu số (Minority) | 47.04% | 75.50% | 57.97% | 200 |
| **MITM** | Thiểu số (Minority) | 48.70% | 100.00% | 65.50% | 243 |
| **Normal** | Đa số / Chuẩn | 99.96% | 99.24% | 99.60% | 4,860 |
| **Password** | Đa số / Chuẩn | 97.08% | 69.77% | 81.19% | 1,998 |
| **Port_Scanning** | Đa số / Chuẩn | 87.43% | 52.48% | 65.59% | 2,014 |
| **Ransomware** | Đa số / Chuẩn | 66.85% | 65.72% | 66.28% | 2,185 |
| **SQL_injection** | Đa số / Chuẩn | 67.46% | 90.59% | 77.33% | 2,062 |
| **Uploading** | Đa số / Chuẩn | 94.10% | 75.27% | 83.64% | 2,054 |
| **Vulnerability_scanner** | Đa số / Chuẩn | 99.40% | 90.67% | 94.84% | 2,015 |
| **XSS** | Đa số / Chuẩn | 81.96% | 80.95% | 81.45% | 2,010 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

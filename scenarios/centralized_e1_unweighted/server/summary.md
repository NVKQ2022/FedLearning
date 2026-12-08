# 📊 Báo cáo Thực nghiệm Kịch bản: `centralized_e1_unweighted`

## 1. Thông số Cấu hình Thực nghiệm (Centralized Upper Bound)
| Tham số | Giá trị | Ý nghĩa thực nghiệm |
| :--- | :--- | :--- |
| **Kịch bản (Scenario)** | `centralized_e1_unweighted` | Scenario E1: Ngưỡng trần hiệu năng tập trung |
| **Chế độ huấn luyện** | `Centralized Training (PyTorch)` | Huấn luyện tập trung toàn bộ dữ liệu trên 1 Server |
| **Kiến trúc mô hình** | `TabularIoTMLPModel` | Mạng nơ-ron đa tầng cho dữ liệu bảng mạng IoT |
| **Số lượng Node/Client** | `1 Central Server` | Không phân mảnh dữ liệu (Không có phân vùng Client) |
| **Số Epoch huấn luyện** | `12 Epochs` | Huấn luyện tập trung với Early Stopping |
| **Chi phí truyền thông** | **0.00 MB** | Không phát sinh giao tiếp mạng phân tán |
| **Độ trôi dạt tham số** | **0.00** | Không có hiện tượng trôi dạt tham số (Client Drift) |

## 2. Kết quả Đánh giá Tổng thể trên Global Test Set (30% Upcoming Data)
| Chỉ số Đánh giá (Metric) | Kết quả (%) | Ý nghĩa theo Đề cương Luận văn KLTN |
| :--- | :---: | :--- |
| **Test Accuracy** | **84.60%** | Độ chính xác tổng thể trên toàn bộ lưu lượng kiểm định |
| **Macro-F1 Score** | **68.13%** | **Chỉ số cốt lõi** đánh giá cân bằng (không thiên lệch lớp đa số) |
| **Weighted-F1 Score** | **83.89%** | F1 có tính trọng số theo tần suất xuất hiện thực tế |
| **Macro-Precision** | **86.85%** | Độ chuẩn xác trung bình trên 8 lớp tấn công |
| **Macro-Recall** | **65.28%** | Tỷ lệ nhận diện trung bình trên 8 lớp tấn công |

## 3. Khả năng Phát hiện các Lớp Tấn công Thiểu số (Minority Attack Recall)
> [!IMPORTANT]
> Trong môi trường mạng IoT, tấn công thiểu số (Web-based, Brute-force) có tần suất thấp nhưng mức độ đe dọa cao, là trọng tâm đánh giá của Luận văn.

| Lớp tấn công thiểu số | Tần suất xuất hiện | Tỷ lệ nhận diện (Recall %) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **Web-based** | 0.49% (Rất hiếm) | **2.15%** | Thách thức do mất cân bằng cực đoan |
| **Brute-force** | 0.26% (Rất hiếm) | **21.20%** | Phát hiện tốt |

## 4. Chi tiết Hiệu năng theo từng Lớp Tấn công (Per-Class Metrics)
| Lớp tấn công (Class) | Phân loại | Precision (%) | Recall (%) | F1-Score (%) | Số mẫu (Support) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Benign** | Đa số / Chuẩn | 80.24% | 87.63% | 83.77% | 329,458 |
| **Brute-force** | Thiểu số (Minority) | 92.23% | 21.20% | 34.48% | 3,919 |
| **DDoS** | Đa số / Chuẩn | 86.36% | 96.77% | 91.27% | 576,601 |
| **DoS** | Đa số / Chuẩn | 87.62% | 59.86% | 71.13% | 219,103 |
| **Mirai** | Đa số / Chuẩn | 99.82% | 99.55% | 99.68% | 63,247 |
| **Recon** | Đa số / Chuẩn | 76.49% | 73.52% | 74.98% | 207,160 |
| **Spoof** | Đa số / Chuẩn | 90.01% | 81.56% | 85.57% | 127,981 |
| **Web-based** | Thiểu số (Minority) | 82.05% | 2.15% | 4.19% | 7,449 |

## 5. Trực quan hóa Đồ thị Thực nghiệm
### 📈 Quỹ đạo Hội tụ và Chi phí Mạng (Convergence & Communication)
![Convergence Trajectory](convergence.png)

### 🎯 Ma trận Nhầm lẫn Toàn diện (Normalized Confusion Matrix 8x8)
![Confusion Matrix](confusion_matrix.png)

### 📊 Tỷ lệ Nhận diện theo Lớp & Tấn công Thiểu số (Per-Class Recall)
![Per-Class Recall](per_class_recall.png)

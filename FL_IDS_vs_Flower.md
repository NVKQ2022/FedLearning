# Đề tài FL-IDS khác gì so với framework Flower?

## 1. Tóm tắt

Đề tài **không cạnh tranh với Flower, mà được xây dựng trên Flower**.

- **Flower** lo phần "động cơ" của Federated Learning: giao tiếp client–server, chạy các round, aggregation và giả lập client.
- **Đề tài** đóng góp một **hệ thống thử nghiệm (testbed) để đánh giá FL cho bài toán IDS trên IoT**, gồm các thành phần mà Flower không cung cấp sẵn.

> Có thể ví như sau: Flower giống PyTorch, còn đề tài giống một bộ benchmark cho một lĩnh vực cụ thể dựng trên PyTorch. Không ai nói benchmark đó "trùng với PyTorch".

---

## 2. Flower đã có gì, đề tài có thêm gì?

| Tầng | Flower đã cung cấp | Phần đề tài tự xây |
|---|---|---|
| Giao tiếp FL | Server/client, gRPC, vòng lặp round | (dùng lại) |
| Aggregation | FedAvg, FedProx có sẵn dưới dạng strategy | Đặt chúng vào cùng một protocol so sánh công bằng |
| Giả lập | Simulation engine | Cấu hình cho Colab, lưu checkpoint lên Drive để chạy lại khi mất phiên |
| Dữ liệu | Công cụ chia dữ liệu tổng quát (có cả Dirichlet) | Pipeline riêng cho CICIoT2023: làm sạch, map 8 lớp, tách train/val/test không rò rỉ, chỉ fit scaler trên train |
| Đánh giá | Hook để tự viết hàm evaluate | Metrics cho IDS: per-class recall, minority recall, confusion matrix, Macro-F1 |
| Chẩn đoán | Không có | Đo client drift, so sánh local và global theo từng lớp, phân tích client nhỏ bị át |
| Quản lý thí nghiệm | Không có | Chạy từ config, nhiều seed, log thống kê partition, tự sinh bảng và biểu đồ |
| Kết quả nghiên cứu | Không có | Các phát hiện về non-IID, μ của FedProx, số client, minority dilution |

---

## 3. Cẩn thận khi viết đóng góp

Hội đồng rất có thể sẽ hỏi "khác gì Flower". Vì vậy, **không nên ghi các mục sau là đóng góp**:

- ❌ "Triển khai FedAvg/FedProx": Flower đã có sẵn, đề tài chỉ tích hợp và cấu hình.
- ❌ "Chia dữ liệu theo Dirichlet": Flower Datasets đã có công cụ này.
- ❌ "Xây dựng hệ thống client–server FL": đây là phần của Flower.

Thay vào đó, ghi rõ:

- ✅ **Sử dụng Flower làm nền tảng thực thi.**
- ✅ Đóng góp là **pipeline dữ liệu, protocol đánh giá, công cụ chẩn đoán và các phát hiện thực nghiệm cho FL-IDS**.

---

## 4. Biến phát hiện thành tính năng của prototype

Phát hiện Client 4 (học tốt lớp Web-based cục bộ nhưng global model về 0%) nên được làm thành một **công cụ chẩn đoán có sẵn trong prototype**, thay vì chỉ là một quan sát.

### Local–Global Class Gap Report

Sau mỗi round, với từng client và từng lớp, hệ thống ghi lại:

- Recall của local model.
- Recall của global model.
- Trọng số aggregation $n_k/N$.
- Tỷ lệ mẫu của lớp đó tại client.

Báo cáo tự động **cảnh báo** khi một client có recall cục bộ cao cho một lớp nhưng global model lại kém ở lớp đó.

**Giá trị:** Flower không có sẵn tính năng này. Đây là một đóng góp **về mặt hệ thống**, gắn trực tiếp với một hiện tượng có thật đã phát hiện trong quá trình thực nghiệm.

---

## 5. Câu định vị gợi ý cho khóa luận

> Khóa luận sử dụng Flower làm nền tảng thực thi Federated Learning. Trên nền tảng đó, đề tài xây dựng một testbed đánh giá FL-IDS gồm pipeline dữ liệu CICIoT2023 không rò rỉ, cơ chế phân vùng non-IID có định lượng, protocol đánh giá tái lập nhiều seed, các chỉ số và công cụ chẩn đoán dành cho bài toán phát hiện xâm nhập (per-class, minority recall, client drift, local–global class gap). Testbed được dùng để phân tích hành vi của FedAvg và FedProx dưới các mức độ không đồng nhất dữ liệu.

---

## 6. Khi demo trước hội đồng

Nên cho thấy luồng:

```text
1 file config → chạy → tự động sinh:
  - bảng kết quả nhiều seed (mean ± std)
  - convergence curve
  - confusion matrix
  - báo cáo Local–Global Class Gap
```

Nếu dùng Flower thuần, người dùng phải tự viết toàn bộ những phần này. Đó là câu trả lời trực quan nhất cho câu hỏi **"khác gì Flower"**.

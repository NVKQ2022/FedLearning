# Cheatsheet 02: Tổng hợp Toàn bộ Metrics (Ý nghĩa, Lý do & Mục đích)

> Mục tiêu: giúp bạn nhớ nhanh **11 thước đo thực tế** mà prototype ghi nhận, hiểu **vì sao cần đo** (không chỉ nhìn `Accuracy`) và **trả lời tự tin** khi hội đồng hỏi.

---

## 1. Nhóm Chất lượng Phát hiện Xâm nhập (Classification)

| Metric | Đo cái gì? | Vì sao cần thiết? | Dùng cho mô-đun nào? |
| :--- | :--- | :--- | :--- |
| **`Accuracy` (%)** | Tỷ lệ đoán đúng trên toàn bộ tập Test. | Quen thuộc, dễ so với các bài báo khác — nhưng **dễ đánh lừa** vì dữ liệu IoT mất cân bằng nặng (bỏ sót sạch tấn công hiếm `Accuracy` vẫn cao). | Mọi mô-đun *(chỉ làm mốc phụ)*. |
| **`Macro-F1` (%)** | Trung bình `F1` của **mọi lớp ngang nhau** (lớp hiếm nặng ký bằng lớp đa số). | **Chỉ số chính:** hễ bỏ sót tấn công hiếm (`MITM`, `Fingerprinting`, `mitm`), `Macro-F1` rớt ngay. | **M1, M3, M5, M6** *(so chất lượng công bằng)*. |
| **`Minority Recall` (%)** | Tỷ lệ bắt trúng các lớp tấn công rất ít mẫu (`< 1%` dữ liệu). | Trong bảo mật IoT, bỏ sót tấn công hiếm nguy hiểm hơn đoán sai lớp thường; giúp phát hiện ngay lúc lớp hiếm bị “xóa sổ” (`0.0%`). | **M1, M3, M4, M5, M6** *(theo dõi tác dụng phụ lên lớp nhỏ)*. |

---

## 2. Nhóm Ổn định & Hội tụ Phân tán (FL Dynamics)

| Metric | Đo cái gì? | Vì sao cần thiết? | Dùng cho mô-đun nào? |
| :--- | :--- | :--- | :--- |
| **`Drift L2`** | Độ lệch trung bình giữa mô hình từng client học xong và mô hình chung trước vòng đó. | Thấy **trực tiếp** các client có bị “chạy lệch hướng” nhau trước khi gộp hay không (thay vì đoán mò qua `F1` cuối). | **M1** (lệch dữ liệu), **M2** (`FedProx` kéo giảm `~3×`), **M5** (tấn công vọt `24.9–50.3`), **M6** (nhiễu DP). |
| **`Local–Global Class Gap` (`Gap Alerts`)** | Số lần client nhận diện tốt một lớp ở cục bộ (`≥ 50%`) nhưng sau khi gộp toàn cục lại tụt thảm (`≤ 20%`, chênh `≥ 30%`). | Lý giải **tại sao** mô hình chung bỏ sót lớp hiếm dù client giữ lớp đó học rất tốt — thước đo chẩn đoán đặc trưng của prototype. | **M1** (`0 → 58`), **M4** (nút yếu bị cắt), **M5** (tấn công / lọc nhầm), **M6** (nhiễu DP). |

---

## 3. Nhóm Truyền thông & Tài nguyên Hệ thống (Systems & Network)

| Metric | Đo cái gì? | Vì sao cần thiết? | Dùng cho mô-đun nào? |
| :--- | :--- | :--- | :--- |
| **`Effective Upload` (MB)** | Tổng dung lượng trọng số **thực sự** client gửi lên sau khi nén (hoặc theo số client được chọn). | Nếu chỉ đo `comm_cost_mb` lý thuyết (`FP32`) thì không chứng minh được hiệu quả của nén trọng số hay tham gia bán phần. | **M3** (`-50%` `FP16`, `-49%` `LayerAdaptive`), **M4** (`-40%` khi `fraction_fit=0.6`). |
| **`SimComm` (s)** | Thời gian truyền mạng mô phỏng (theo `RTT`, `jitter`, `loss`, `bandwidth` và `payload` sau nén) của nút chậm nhất **được giữ lại**. | **Không phụ thuộc tốc độ CPU máy chạy**, nên phản ánh sạch tác động của mạng yếu, nén trọng số và việc cắt bỏ nút chậm. | **M2** (mạng 5 tầng vọt lên), **M3** (cắt `~48%`), **M4** (giảm mạnh khi drop straggler). |
| **`SimTotal` / `Sim Round Time` (s)** | Tổng thời gian vòng đồng bộ = `max(tính toán + truyền mạng)` của các nút hợp lệ. | Thể hiện đúng nút cổ chai của FL đồng bộ (“cả lớp phải chờ bạn nộp chậm nhất”). | **M2, M4** *(so trước–sau 5 tầng / `DeadlineDrop`)*. |
| **`Straggler Ratio` (`P95 / Avg`)** | Tỷ số giữa thời gian nhóm chậm nhất (`P95`) và thời gian trung bình. | Phân biệt rõ **bất đối xứng phần cứng** (tỷ số cao `≥ 2.0`) với việc có cắt bỏ nút hay không. | **M2, M4** *(xác nhận `Het. 5-Tier` tạo straggler thật)*. |
| **`Dropped Ratio`** | Tỷ lệ client bị loại do vượt hạn chót `deadline_sec` (hoặc lỗi) trong vòng. | Xác minh `DeadlineDropPolicy` có cắt đúng số nút quá hạn và cắt bao nhiêu %. | **M4** (`0.0` ở `NoOp`, `0.2` ở `DeadlineDrop`). |
| **`OOM Alerts`** | Số client có đỉnh RAM thực đo (`peak_rss_mb`) vượt trần `memory_limit` giả lập. | Cảnh báo sớm mô hình/cấu hình dễ tràn RAM trên thiết bị nhúng (`256–512 MB`) mà **không làm sập** vòng chạy thí nghiệm. | **M2** (`0` ở đồng nhất, `2` ở `Het. 5-Tier`). |

---

## Câu chốt nhớ nhanh trong 10 giây (khi bảo vệ)
- **3 metric phân loại (`Acc`, `Macro-F1`, `Minority Recall`):** *Mô hình còn bắt được tấn công (nhất là lớp hiếm) không?*
- **2 metric hội tụ (`Drift L2`, `Class-Gap`):** *Các client có chạy lệch hướng hoặc làm mất tri thức lớp hiếm khi gộp không?*
- **6 metric hệ thống (`Upload`, `SimComm`, `SimTotal`, `P95/Avg`, `Drop`, `OOM`):** *Ràng buộc IoT yếu, nén mạng, nút chậm và giới hạn RAM đang phản ứng đúng thiết kế chưa?*

> **Lưu ý khi so sánh giữa hai máy chạy khác nhau (Colab vs Local):** luôn ưu tiên **`SimComm`**, **`Upload`**, **`Drop`**, **`P95/Avg`**, **`Macro-F1`**, **`Drift L2`**, **`Gap Alerts`** vì chúng không phụ thuộc tốc độ CPU máy chạy; `SimTotal` có chứa thời gian thực đo `t_train` nên chỉ so cùng máy.

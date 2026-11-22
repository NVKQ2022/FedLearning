# 📅 Nhật ký Tiến độ & Lịch sử Thực hiện Dự án (Project Progress & Milestones Log)

> **Cập nhật:** 22/11/2026  
> **Đề tài:** *Xây dựng và đánh giá Prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu Non-IID*  
> **Sinh viên:** Nguyễn Việt Kỳ Quân — 23521267  
> **Cán bộ hướng dẫn:** PGS. TS. Lê Trung Quân  
> **Khoa / Trường:** Khoa Mạng máy tính và Truyền thông, Trường ĐH Công nghệ Thông tin (ĐHQG-HCM)

---

## 📌 Tổng quan Tiến độ Toàn diện (Project Status at a Glance)

* **Tổng số kịch bản thực nghiệm:** **39 kịch bản hoàn chỉnh (100% logging artifacts)** từ E1 đến E6.
* **Tập dữ liệu đo kiểm:** Benchmark an ninh mạng IoT quy mô lớn **CICIoT2023** ($5,116,391$ mẫu dòng mạng, $39$ đặc trưng lưu lượng, $8$ phân lớp tấn công).
* **Kiến trúc Prototype:** Nền tảng phân tán **Flower gRPC** đa tiến trình thực thụ kết nối qua TCP/IP sockets; mô hình mạng nơ-ron **TabularIoTMLP** ($13,896$ tham số $\approx 55.7\text{ KB}$, độ trễ phân loại $0.018\text{ ms/gói}$, thông lượng xử lý $>54,000\text{ gói/giây}$ trên CPU).
* **Tình trạng Báo cáo Khóa luận (`thesis_report/main.pdf`):** 
  - Hoàn thiện chuẩn mực cấu trúc **5 chương** bám sát [structure.md](file:///home/quan/projects/FedLearning/thesis_report/structure.md).
  - Phần thân bài gồm **22 trang số Ả Rập** chặt chẽ, học thuật, chuẩn hóa thuật ngữ chuyên ngành sang tiếng Anh.
  - Tích hợp đầy đủ **3 Phụ lục (Appendix A, B, C)**.
  - Trình biên dịch `Tectonic` tự động, **0 Overfull `\hbox`**, bố cục trang cân đối và nhất quán.

---

## ⏳ Lịch sử Tiến độ Theo Dòng Thời gian (Chronological Progress Timeline)

Dưới đây là tiến trình triển khai dự án được tái hiện dựa trên lịch sử commit của repository:

```
[Cuối 09/2026] ──► [Tháng 10/2026] ──► [Đầu 11/2026] ──► [Giữa 11/2026] ──► [20 - 22/11/2026]
 Khởi tạo Dự án     Flower gRPC &       Ma trận Đa Tham      Chuẩn hóa Báo cáo    Hoàn thiện 39 Kịch bản
 & Đọc Tài liệu     Baseline E1         số & Pareto Point    5 Chương & Hình vẽ   Scalability Non-IID
```

---

### Giai đoạn 1: Khởi tạo Nền tảng, Khảo sát Tài liệu & Thiết kế Kiến trúc (27/09/2026 – 05/10/2026)
*Giai đoạn đặt nền móng lý thuyết, kiểm soát rò rỉ dữ liệu và xây dựng khung module mã nguồn chuẩn.*

* **Thiết lập đề cương & môi trường:**
  - Khởi tạo đề cương khóa luận (Thesis Proposal), cấu trúc repository chuẩn phân lớp (`src/data/`, `src/models/`, `src/federated/`, `src/training/`, `src/evaluation/`).
  - Cấu hình quản lý môi trường, dependencies (PyTorch, Flower, Scikit-learn, Ray).
* **Khảo sát tài liệu học thuật (Literature Review):**
  - Thu thập, đọc và lập bảng ma trận kiểm toán (Audit Matrix) từ hơn 12 công trình khoa học kinh điển: FedAvg (McMahan et al., 2017), FedProx (Li et al., 2020), SCAFFOLD (Karimireddy et al., 2020), Flower Framework (Beutel et al., 2020), CICIoT2023 (Neto et al., 2023),...
  - Lưu trữ thành hệ thống thẻ trích xuất sâu tại [paper_audit_and_matrix.md](file:///home/quan/projects/FedLearning/notes/paper_audit_and_matrix.md).
* **Module Xử lý Dữ liệu Leakage-free:**
  - Hiện thực hóa module tiền xử lý [preprocess.py](file:///home/quan/projects/FedLearning/src/data/preprocess.py) với `RobustScaler` (chỉ fit trên $70\%$ train, triệt tiêu rò rỉ phân phối vào $30\%$ test).
  - Thuật toán phân hoạch dữ liệu non-IID [partition.py](file:///home/quan/projects/FedLearning/src/data/partition.py) mô phỏng phân phối Dirichlet Label Skew ($\alpha \in \{1.0, 0.5, 0.1\}$).
* **Thiết kế Mô hình & Bộ Tối ưu Cục bộ:**
  - Xây dựng mô hình gọn nhẹ [mlp.py](file:///home/quan/projects/FedLearning/src/models/mlp.py) (`TabularIoTMLP`: $39 \to 128 \to 64 \to 8$).
  - Hiện thực hóa [focal_loss.py](file:///home/quan/projects/FedLearning/src/losses/focal_loss.py) và bộ huấn luyện cục bộ [federated_trainer.py](file:///home/quan/projects/FedLearning/src/training/federated_trainer.py) tích hợp trực tiếp Proximal Penalty Term của FedProx.

---

### Giai đoạn 2: Hiện thực hóa Flower gRPC & Đo kiểm Centralized Baseline (05/10/2026 – 30/10/2026)
*Giai đoạn biến các thuật toán lý thuyết thành hệ thống chạy thực nghiệm phân tán thực tế.*

* **Kiến trúc Phân tán Đa tiến trình qua Socket gRPC:**
  - Hiện thực hóa `FlowerIoTClient` và `FlowerIoTServerStrategy` trong [flower_client.py](file:///home/quan/projects/FedLearning/src/federated/flower_client.py) và [flower_server.py](file:///home/quan/projects/FedLearning/src/federated/flower_server.py).
  - Xây dựng trình điều phối [grpc_runner.py](file:///home/quan/projects/FedLearning/src/federated/grpc_runner.py) tự động khởi chạy Server và $K$ tiến trình Client độc lập trên hệ điều hành, giao tiếp socket TCP/IP qua cổng mạng thực.
* **Huấn luyện Centralized Upper-Bound (Kịch bản E1):**
  - Chạy mô hình tập trung trên toàn bộ $3.58$ triệu mẫu train của CICIoT2023.
  - Kết quả đạt **Macro-F1: 63.70%**, Recall của các lớp thiểu số đạt rất cao: `Web-based`: $52.41\%$, `Brute-force`: $53.36\%$.
  - Khẳng định mạng MLP có đủ năng lực nội tại (*Model Capacity*) để nhận diện các đòn tấn công hiếm khi có đầy đủ dữ liệu.
* **Xây dựng Bộ Ghi chú Học thuật & Bản thảo Báo cáo Đầu tiên:**
  - Soạn thảo bộ ghi chú nghiên cứu chuyên sâu gồm 5 phần (`01_thesis_positioning` đến `05_scientific_value_roadmap`) làm cẩm nang bảo vệ trước hội đồng.
  - Thiết lập khung báo cáo LaTeX đầu tiên 6 chương.

---

### Giai đoạn 3: Khảo sát Lưới Đa Tham số $\mu$ & Khám phá Đột phá Pareto Sweet Spot (07/11/2026 – 14/11/2026)
*Giai đoạn phát hiện các quy luật khoa học mang tính đóng góp cốt lõi của khóa luận.*

* **Hoàn thành 23 Kịch bản Thực nghiệm Cơ sở (E1 đến E6):**
  - Đo kiểm toàn diện các nhóm: E2 (IID $K=5$), E3 (Mild Non-IID $\alpha=1.0$), E4 (Moderate Non-IID $\alpha=0.5$), E5 (Severe Non-IID $\alpha=0.1$) và E6 (Scalability IID $K=7, 10$).
  - Khảo sát lưới siêu tham số $\mu \in \{0.001, 0.01, 0.025, 0.05\}$ đối chứng trực tiếp với baseline FedAvg ($\mu=0.0$).
* **Phát hiện Đột phá 1: "Vực thẳm triệt tiêu lớp thiểu số" (Minority Extinction Cliff):**
  - Chứng minh bằng thực nghiệm rằng khi $\mu \ge 0.01$, Recall của `Brute-force` lập tức rơi tự do về $0.00\%$ ở mọi chế độ phân phối.
  - Luận giải cơ chế toán học: Lực đàn hồi $\mu (\mathbf{w} - \mathbf{w}_t)$ đè bẹp gradient thưa thớt của các lớp hiếm, làm mất đi tính dẻo cục bộ (*Local Plasticity*).
* **Phát hiện Đột phá 2: "Universal Pareto Sweet Spot" tại $\mu = 0.001$:**
  - Định vị cấu hình $\mu = 0.001$ tối ưu trên toàn bộ phổ dữ liệu: giúp giảm Parameter Drift từ $78.7\%$ đến $90.8\%$ mà vẫn bảo toàn khả năng nhận diện `Brute-force` ($12.38\% - 16.97\%$).
  - Tại $\alpha=0.1$, $\mu=0.001$ đạt Macro-F1 $57.42\%$, vượt qua cả FedAvg chuẩn ($53.25\%$) và bỏ xa FedProx mặc định $\mu=0.05$ ($43.01\%$).

---

### Giai đoạn 4: Chuẩn hóa Học thuật, Tái cấu trúc Báo cáo 5 Chương & Trực quan hóa Tối giản (15/11/2026 – 18/11/2026)
*Giai đoạn hoàn thiện văn bản, cô đọng nội dung và nâng tầm thẩm mỹ khoa học.*

* **Chuẩn hóa Thuật ngữ Chuyên ngành:**
  - Chuyển đổi và chuẩn hóa toàn bộ các thuật ngữ kỹ thuật sang tiếng Anh chuyên môn (Parameter Drift, Dirichlet Skew, Holdout Test Set, Master Benchmark Matrix,...).
* **Tái cấu trúc Khóa luận theo [structure.md](file:///home/quan/projects/FedLearning/thesis_report/structure.md):**
  - Tái cấu trúc báo cáo từ 6 chương sang 5 chương chuẩn của UIT (gộp Implementation, Testing Scenarios và Results vào Chương IV).
  - Tối ưu hóa dung lượng phần nội dung chính gồm đúng **21 trang số Ả Rập** (cô đọng, súc tích, loại bỏ nội dung rườm rà).
* **Vẽ lại Figure IV.4 (Pareto Frontier) Phong cách Minimalist:**
  - Tự động hóa trích xuất số liệu từ các file `metrics.json` và `round_history.json` để vẽ lại biểu đồ 4 ô (a, b, c, d) tối giản, thanh lịch, chuẩn mực cho bài báo khoa học.
* **Xây dựng Trình Biên dịch Tự động [build_report.sh](file:///home/quan/projects/FedLearning/build_report.sh):**
  - Tích hợp trình biên dịch `Tectonic`, giải quyết triệt để toàn bộ các cảnh báo Overfull `\hbox`.

---

### Giai đoạn 5: Hoàn thiện 16 Kịch bản Scalability Non-IID & Củng cố Luận văn Bảo vệ (20/11/2026 – 22/11/2026)
*Giai đoạn hoàn tất ma trận thực nghiệm đỉnh cao và củng cố toàn diện sức mạnh phản biện.*

* **Thực hiện và Ghi nhận 16 Kịch bản Mở rộng Quy mô Non-IID:**
  - Triển khai lưới thực nghiệm đầy đủ cho $K=7$ và $K=10$ clients trên cả hai môi trường $\alpha=1.0$ (E3) và $\alpha=0.1$ (E5) với toàn bộ 4 mức $\mu \in \{0.001, 0.01, 0.025, 0.05\}$.
  - Nâng tổng số kịch bản của toàn dự án lên **39 kịch bản hoàn chỉnh**.
* **Phát hiện Khoa học Mới về Mở rộng Quy mô (Scalability Insights):**
  1. *Tính bền vững của Sweet Spot ở Non-IID nhẹ ($\alpha=1.0$):* F1 duy trì độ ổn định cao ($66.28\% \to 65.56\% \to 64.87\%$), chi phí truyền thông tăng tuyến tính hoàn hảo ($5.30\text{ MB} \to 7.42\text{ MB} \to 10.60\text{ MB}$).
  2. *Rào cản phân tán cực đoan (Severe Heterogeneity Dilution Barrier tại $\alpha=0.1, K \ge 7$):* Việc mở rộng số node làm phân mảnh dữ liệu lớp hiếm quá mức, dẫn đến suy giảm ranh giới phân loại sau tổng hợp toàn cục ($57.42\% \to 46.43\% \to 36.82\%$).
  3. *Tính bất biến toán học của chặn Drift ($L_2$ Invariance):* Chặn trôi dạt tham số của FedProx luôn được bảo toàn nghiêm ngặt theo giá trị $\mu$ độc lập với số node tham gia.
* **Tích hợp Toàn diện vào Báo cáo Khóa luận:**
  - Mở rộng nhóm E6 trong Bảng chính Table IV.1 (Trang PDF 21).
  - Nâng cấp phân tích tại Mục IV.3.3 (Trang PDF 23).
  - Tạo mới **Phụ lục C** (Table C.1 - Trang PDF 33) lưu trữ chi tiết toàn bộ 16 kịch bản mở rộng quy mô.

---

## 📊 Danh mục Tổng hợp 39 Kịch bản Thực nghiệm (Master Scenario Matrix)

| Nhóm | Số kịch bản | Môi trường dữ liệu | Thuật toán & Cấu hình | Client ($K$) | Ý nghĩa Đóng góp |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **E1** | 1 | Tập trung (Centralized) | TabularIoTMLP (AdamW, lr=0.001) | N/A | Xác lập mốc cận trên lý thuyết (*Upper-bound Baseline*). |
| **E2** | 5 | IID (Đồng nhất) | FedAvg & FedProx ($\mu \in \{0.001, 0.01, 0.025, 0.05\}$) | $K=5$ | Đo kiểm hiệu năng trong điều kiện lý tưởng & độ nhạy của $\mu$. |
| **E3** | 13 | Mild Non-IID ($\alpha=1.0$) | FedAvg & FedProx ($\mu \in \{0.001, 0.01, 0.025, 0.05\}$) | $K=5, 7, 10$ | Khảo sát tính ổn định và khả năng mở rộng ở môi trường thực tế. |
| **E4** | 5 | Moderate Non-IID ($\alpha=0.5$) | FedAvg & FedProx ($\mu \in \{0.001, 0.01, 0.025, 0.05\}$) | $K=5$ | Đo kiểm tại ngưỡng bắt đầu suy thoái phân phối. |
| **E5** | 13 | Severe Non-IID ($\alpha=0.1$) | FedAvg & FedProx ($\mu \in \{0.001, 0.01, 0.025, 0.05\}$) | $K=5, 7, 10$ | Khảo sát giới hạn chịu đựng cực đoan & rào cản phân tán dữ liệu. |
| **E6** | 2 | Scalability IID | FedAvg | $K=7, 10$ | Đo kiểm tính tuyến tính của chi phí truyền thông theo số lượng node. |
| **Tổng** | **39** | **Đa môi trường** | **Đa thuật toán & đa tham số** | **$K \in \{5, 7, 10\}$** | **Bộ dữ liệu thực nghiệm hoàn chỉnh, vững chắc.** |

---

## 🎯 Kế hoạch & Định hướng Kế tiếp (Next Actionable Roadmap)

1. **Chuẩn bị Bảo vệ Khóa luận:**
   - Bảo đảm slide thuyết trình tập trung vào: Prototype gRPC thực tế, Phát hiện phản nghiệm (*Minority Extinction Cliff*), và Vùng tối ưu Pareto $\mu=0.001$.
   - Sử dụng bộ câu hỏi phản biện trong [04_defense_strategy_and_reviewer_qa.md](file:///home/quan/projects/FedLearning/notes/04_defense_strategy_and_reviewer_qa.md).
2. **Định hướng Nâng cấp thành Bài báo Khoa học Quốc tế (Paper Submission):**
   - Đóng gói bảng thông số phần cứng thiết bị biên (*Edge-Device Resource & Latency Profile*): $13,896$ tham số, $0.018\text{ ms/gói}$, $54,273\text{ gói/giây}$.
   - Chạy bổ sung kịch bản **Local-Only Baseline** (chứng minh lợi ích hợp tác của FL).
   - Thử nghiệm giải pháp **Imbalance-Aware FedProx** (Weighted Focal Loss) để khôi phục lớp thiểu số tại $\mu=0.01$, tạo đóng góp phương pháp độc quyền cho các tạp chí Q1 (IEEE IoT-J / IEEE TDSC).

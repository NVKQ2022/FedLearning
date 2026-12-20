# 🛡️ Ghi chú 04: Chiến lược Bảo vệ Khóa luận & Bộ Q&A Phản biện (Phiên bản Đồng bộ 44 Kịch bản)

> **Cập nhật:** 09/12/2026 (Đồng bộ hoàn toàn theo `main.pdf`, `slides.pdf`, và kiến trúc Testbed trên nền Flower)  
> **Đề tài:** *Xây dựng và đánh giá Prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu Non-IID*  
> **Sinh viên thực hiện:** Nguyễn Việt Kỳ Quân — 23521267 | **CBHD:** PGS. TS. Lê Trung Quân

---

## 1. Định vị Bản chất khi Trình bày Trước Hội đồng

Trước khi trả lời bất kỳ câu hỏi nào, cần giữ nhất quán **3 nguyên tắc phòng thủ** (không *over-claim*, không né tránh giới hạn):

1. **Nói đúng bản chất:** Đây là một **Nghiên cứu Thực nghiệm Có kiểm soát & Testbed Đánh giá FL-IDS** dựng *trên nền thực thi của Flower (`1.39.0`)* — sử dụng `TabularIoTMLPModel` (`13,896` tham số = `54.28 KB` FP32), pipeline CICIoT2023 không rò rỉ, công cụ chẩn đoán **Local–Global Class Gap Report** (`src/evaluation/class_gap.py`) và CLI runner từ cấu hình YAML/JSON (`scripts/run_experiment.py`), đánh giá **44 kịch bản đối chứng** (`2 Centralized E1` + `4 Local-Only E0` + `38 Flower gRPC E2–E6`) trên tập kiểm thử cô lập `30%` (`1,534,918` mẫu).
2. **Xem điểm thất bại là kết quả quan sát trung thực:** Không che giấu việc `Web-based` đạt Recall thấp (`0.85%` IID, `0.00%` $\alpha=0.1$) hay việc `FedProx` ($\mu \ge 0.01$) kéo `Brute-force` về `0.00%`; coi đó là bằng chứng định lượng chỉ ra giới hạn của cấu hình hiện tại.
3. **Luôn trích đúng số liệu đã đo:** Mọi con số trả lời phải khớp trực tiếp với [`thesis_report/main.pdf`](file:///home/quan/projects/FedLearning/thesis_report/main.pdf) và [`thesis_slides/slides.pdf`](file:///home/quan/projects/FedLearning/thesis_slides/slides.pdf).

---

## 2. Bộ 12 Câu hỏi Phản biện Trọng tâm & Kịch bản Trả lời (Q&A)

---

### Nhóm A — Phương pháp luận, Thiết kế Mô hình & Công bằng Đối chứng

#### ❓ Câu 1: *"Tại sao đề tài chỉ dùng FedAvg và FedProx có sẵn mà chưa có thực nghiệm cho thuật toán mới (như Decoupled FL)?"*
* **Gợi ý trả lời (~30 giây):**
  > *"Dạ thưa Thầy/Cô, đúng như đã xác định trong Đề cương chi tiết, đề tài của em ưu tiên định vị là nghiên cứu thực nghiệm và xây dựng nguyên mẫu hệ thống phân tán trên gRPC, không đặt mục tiêu phát minh thuật toán tối ưu mới.
  >
  > Trong thực nghiệm FL-IDS, nhiều nghiên cứu vội đề xuất biến thể phức tạp nhưng chưa có hệ thống baseline đối chứng sạch rò rỉ trên đa tiến trình thật. Em tập trung dựng trọn vẹn pipeline `60/10/30` không rò rỉ dữ liệu, đo kiểm toàn diện **44 kịch bản** để vạch rõ ranh giới suy giảm theo $\alpha$, lưới $\mu$, mở rộng $K$ và tài nguyên CPU/RAM. Từ các quan sát vi mô đó (như nút C4 mất `95.61%` Web-based Recall khi gộp), phần hướng mở rộng đề xuất `Decoupled FL (FedPer/FedRep)` để giải quyết ở giai đoạn nghiên cứu tiếp theo ạ."*

---

#### ❓ Câu 2: *"E1 Centralized của em dùng `balanced` class weights (Web Recall `52.41%`), còn FL E2–E6 và Local-Only dùng `unweighted` Focal Loss (`0.85%`). So sánh như vậy có bị lệch công thức loss không?"*
* *(Đây là câu hỏi rất sắc — trả lời dựa trên kịch bản đối chứng `centralized_e1_unweighted` đã chạy bổ sung):*
  > *"Dạ đúng ạ, nhận ra biến nhiễu này nên em đã chạy bổ sung thêm kịch bản đối chứng **`centralized_e1_unweighted`** dùng chính xác cùng cấu hình **Unweighted `MultiClassFocalLoss` ($\gamma=2.0$)** như toàn bộ 38 kịch bản FL và 4 kịch bản Local-Only.
  >
  > Nhờ có cả hai biến thể tập trung, em tách rạch ròi được **hai tầng nguyên nhân** trên cùng tập holdout `1.53M` mẫu:
  > 1. **Do mất cân bằng `147.11:1` khi bỏ class weights (`E1 balanced` $\to$ `E1 unweighted`):** bản tập trung tăng Accuracy từ `78.69%` lên **`84.60%`** và Macro-F1 từ `63.70%` lên **`68.13%`** (lúc này thực sự là cận trên của E2 `84.52% / 67.75%`), nhưng bản thân `Web-based` Recall đã giảm từ `52.41%` (với Precision chỉ `5.53%`) xuống còn **`2.15%`** (Precision `82.05%`).
  > 2. **Do phân tán và phép gộp $n_k/N$ (`E1 unweighted` $\to$ `E2 FedAvg`):** cùng dùng `unweighted` loss, chuyển sang FL IID ($K=5$) làm `Web-based` Recall giảm thêm hơn `60%` tương đối từ `2.15%` xuống **`0.85%`** (`0.39%` ở $K=10$, và `0.00%` ở $\alpha=0.1$), trong khi `Brute-force` vẫn giữ tương đương (`21.20%` vs `20.75%`)."*

---

#### ❓ Câu 3: *"Vì sao em cố ý bỏ `BatchNorm` khỏi kiến trúc `TabularIoTMLPModel`? Mạng chỉ có `13,896` tham số liệu có quá nhỏ để học bộ dữ liệu hơn 5 triệu dòng không?"*
* **Gợi ý trả lời:**
  > *"Dạ có hai lý do ạ:
  > 1. **Về việc bỏ `BatchNorm`:** Trong môi trường Non-IID ($\alpha=0.1$), mỗi client sở hữu các phân lớp rất lệch nhau (`C1` chủ yếu DDoS, `C3` chủ yếu Benign) nên giá trị `running_mean` và `running_var` cục bộ bị phân kỳ. Khi Server lấy trung bình trọng số các lớp BatchNorm từ nhiều phân phối khác nhau sẽ làm sai lệch thống kê suy luận toàn cục; thay vào đó em dùng `log1p + RobustScaler` ổn định hóa đầu vào trước và chỉ giữ `Dropout(0.2)`.
  > 2. **Về năng lực mô hình (`39 -> 128 -> 64 -> 8`, 13,896 tham số = `54.28 KB`):** Ở kịch bản tập trung, mô hình đạt `84.60%` Acc / `68.13%` F1 (`unweighted`) và bắt được tới `52.41%` Web-based / `53.36%` Brute-force khi bật trọng số (`balanced`). Do đó nút thắt ở FL không phải do thiếu số lượng tham số, mà do đánh đổi phần cứng gọn nhẹ ở biên và cơ chế gộp tham số trên dữ liệu mất cân bằng."*

---

#### ❓ Câu 4: *"Nếu `Local-Only` đạt trung bình tới `94.85%` Accuracy ở $\alpha=0.1$ (Slide 8), tại sao các gateway không tự train riêng cho nhanh mà phải chạy FL tốn thời gian và băng thông?"*
* **Gợi ý trả lời:**
  > *"Dạ con số `94.85%` là trên **Local Test 20% nội bộ** của chính từng trạm — đây là hiện tượng **Local Illusion** mà em đã kiểm chứng ở Slide 8: vì ở $\alpha=0.1$, mỗi trạm gần như chỉ chứa 1–2 loại tấn công chủ đạo (`C0` 68.33% DoS, `C2` 88.67% Mirai, `C3` 83.51% Benign), nên test trên phân phối quen thuộc của nó cho điểm rất cao (`C0` đạt `98.94%`).
  >
  > Tuy nhiên khi đánh giá trên **Global Holdout Test 30%** (`1.53M` mẫu đủ 8 loại tấn công — tức giả sử một loại tấn công mới từ vùng mạng khác tràn sang), `C0` lập tức tụt xuống còn `39.71%` Acc / `24.94%` Macro-F1; trung bình cả 5 client tự học chỉ đạt **`26.88% +- 5.25%`** Macro-F1 (`C3` thấp nhất `19.06%`). Trong khi đó, cộng tác qua FL (`FedProx mu=0.001`) nâng Macro-F1 toàn cục lên **`57.42%`** (**+30.54%** điểm phần trăm, cao hơn gấp đôi Local-Only)."*

---

### Nhóm B — Thuật toán FedAvg, FedProx, C0–C4 & Scalability

#### ❓ Câu 5: *"Tại sao dùng `FedProx` với mức chuẩn hay gặp $\mu=0.05$ lại cho kết quả thấp hơn `FedAvg` (`59.06%` vs `67.75%` ở IID; `43.01%` vs `53.25%` ở $\alpha=0.1$), và vì sao $\mu \ge 0.01$ kéo `Brute-force` về `0.00%`?"*
* **Gợi ý trả lời:**
  > *"Dạ điều này không mâu thuẫn với bài báo gốc FedProx (Li et al., 2020), mà cho thấy sự khác biệt khi đưa FedProx vào dữ liệu bảng mất cân bằng nặng (`147.11:1`):
  > - Đúng chức năng thiết kế, số hạng phạt $\frac{\mu}{2}\|\mathbf{w}-\mathbf{w}_t\|_2^2$ ghìm chặt client drift giảm rất mạnh (**giảm 94.6%–97.1%** ở $\mu=0.05$, $L_2$ norm chỉ còn `0.52–0.65`).
  > - Tuy nhiên khi $\mu \ge 0.01$, lực kéo về mô hình toàn cục $\mathbf{w}_t$ (đang bị gradient của DDoS/DoS chi phối) quá mạnh, khiến gradient thưa thớt của lớp hiếm `Brute-force` (`0.26%`) không đủ thắng phạt proximal $\to$ Recall rơi về `0.00%` trong **cả 4 chế độ** (kể cả IID và $\alpha=1.0$). Ở $\mu=0.05, \alpha=0.1$, ngay cả lớp `Mirai` cũng tụt F1 từ `95.28%` xuống `47.25%`.
  > - Trong 4 giá trị $\mu$ đã thử (`{0.001, 0.01, 0.025, 0.05}`), mức nhẹ **$\mu=0.001$** cho điểm cân bằng tốt nhất: vẫn giảm Drift **78.7%–90.8%** (`22.39 -> 2.06` ở $\alpha=0.1$), vẫn giữ lại được khả năng nhận diện `Brute-force` (`12.38%`) và đạt Macro-F1 **`57.42%`** ở $\alpha=0.1$ (cao hơn FedAvg `53.25%`)."*

---

#### ❓ Câu 6: *"Cụ thể ở Slide 8, tại sao `Client 4` tự học phát hiện được `95.61%` `Web-based`, nhưng khi gộp FedAvg lại rớt về `0.00%`?"*
* **Gợi ý trả lời:**
  > *"Dạ vì phép trung bình của `FedAvg` nhân tỷ lệ thuận theo số lượng mẫu $n_k / N$ của từng client ạ. Ở phân vùng $\alpha=0.1$ (`seed=42`):
  > - **`C4` (`Client 4`)** chỉ có **`3,565`** mẫu train (chiếm đúng **`0.17%`** tổng mạng), nhưng có tới `67.69%` mẫu là `Web-based` nên khi tự học nó đạt `95.61%` Web Recall.
  > - Ngược lại, **`C1` (`Client 1`)** giữ tới **`1,157,111`** mẫu train (chiếm **`53.85%`** tổng mạng, chủ yếu `DDoS` với Web Recall `0.00%`), cộng với `C3` (`25.57%`) và `C0` (`15.78%`).
  >
  > Khi tổng hợp $\mathbf{w} = \sum \frac{n_k}{N}\mathbf{w}^{(k)}$, trọng số cập nhật của `C4` chỉ chiếm `0.0017` so với `0.5385` của `C1`, nên tri thức phân loại `Web-based` của `C4` bị các client đa số lấn át về `0.00%`."*

---

#### ❓ Câu 7: *"Tại sao khi tăng quy mô client $K: 5 \to 7 \to 10$, mô hình giữ ổn định ở $\alpha=1.0$ (`66.28% -> 64.87%`) nhưng tụt rất nhanh ở $\alpha=0.1$ (`57.42% -> 46.43% -> 36.82%`)?"*
* **Gợi ý trả lời:**
  > *"Dạ do tổng tập huấn luyện cố định `3.07M` mẫu bị chia nhỏ dần khi tăng $K$:
  > - Ở **IID và Non-IID nhẹ ($\alpha=1.0$)**, mỗi client vẫn còn đủ đại diện các lớp tấn công, nên gộp lại Macro-F1 gần như ổn định (suy giảm `<1.41%` từ `66.28% -> 64.87%`) và vẫn giữ được `Brute-force` (`16.97% -> 10.46%`).
  > - Ở **Non-IID khắc nghiệt ($\alpha=0.1$)**, tăng lên $K=7, 10$ làm phân mảnh cục bộ quá nhỏ: nhiều nút gần như khuyết hoàn toàn các lớp thiểu số và phân hóa hướng tối ưu đối nghịch nhau (**Dilution Barrier**), làm mô hình gộp giảm xuống `46.43%` ($K=7$) và `36.82%` ($K=10$) — dù vậy vẫn cao hơn trung bình tự học cô lập Local-Only (`26.88%`).
  > - Đồng thời trong phạm vi $K=5..10$, độ lớn Drift $L_2$ của FedProx bị giữ ổn định quanh mức phụ thuộc $\mu$ (`1.71–2.17` ở $\mu=0.001$, `0.56–0.61` ở $\mu=0.05$) hơn là phụ thuộc $K$."*

---

### Nhóm C — Hạ tầng gRPC, Thời gian Thực thi & Tài nguyên CPU/RAM Biên

#### ❓ Câu 8: *"Chạy trên một máy qua `localhost` (loopback) thì có phản ánh đúng hệ thống phân tán không? Sao chưa test trên Raspberry Pi hay mạng Wi-Fi có mất gói?"*
* **Gợi ý trả lời:**
  > *"Dạ điểm khác biệt là hệ thống của em không giả lập vòng lặp tuần tự trong một tiến trình Python, mà khởi chạy **Server và $K$ Clients thành các tiến trình OS độc lập**, mỗi client khóa đúng **1 luồng CPU** (`torch.set_num_threads(1)`), truyền tải tensor nhị phân qua **Flower gRPC trên socket TCP/IP thực** và đo thời gian/RAM riêng cho từng tiến trình.
  >
  > Việc chạy qua loopback trong phòng thí nghiệm nhằm **cô lập biến số thực nghiệm**: đảm bảo mọi chênh lệch về hội tụ hay Straggler hoàn toàn do độ lệch phân phối dữ liệu $\alpha$ và tham số $\mu, K$, không bị nhiễu bởi mất gói Wi-Fi hay ngắt kết nối ngẫu nhiên. Tuy nhiên em cũng thẳng thắn ghi nhận đây là giới hạn kỹ thuật của prototype ở Slide 12 (Chưa mô phỏng *packet loss/jitter/client dropouts* hay chạy trên phần cứng Raspberry Pi/Jetson Nano thực tế)."*

---

#### ❓ Câu 9: *"RAM huấn luyện 1 client tốn tới `500.66 - 541.39 MB` (suy luận `360.36 MB`), thiết bị IoT biên làm sao chạy nổi?"*
* **Gợi ý trả lời (trích trực tiếp từ [`edge_resource_benchmark.json`](file:///home/quan/projects/FedLearning/reports/edge_resource_benchmark.json)):**
  > *"Dạ nếu tách riêng dấu chân bộ nhớ trong bảng đo kiểm Linux kernel (`VmHWM`), **`218.7 MB` (suy luận) đến `~374.2 MB` (huấn luyện)** thực chất là dung lượng nền của **Python + thư viện PyTorch/Flower gRPC**, còn bản thân trọng số mô hình chỉ nặng **`54.28 KB`**, bộ đệm suy luận chỉ tăng thêm **`+5.00 MB`**, và bản sao `global_ref` của FedProx chỉ tốn thêm **`+0.53 MB`**.
  >
  > Vì vậy, hệ thống này được thiết kế đặt tại tầng **IoT Edge Gateway / Router công nghiệp (có 1–4 GB RAM)** quản lý lưu lượng mạng con, chứ không nhúng trực tiếp vào vi điều khiển cảm biến MCU. Trên gateway đó, chỉ cần **1 luồng CPU** (không cần GPU) mô hình đạt độ trễ **`15.95 µs/flow`** (`62,102.9 flows/s` ở $B=1$ và `2.05M flows/s` ở $B=64$), hoàn toàn đáp ứng tốc độ xử lý luồng tại biên; và khi đóng gói triển khai thực tế bằng ONNX/C++ Runtime thì chi phí ~220 MB runtime Python cũng sẽ giảm mạnh."*

---

#### ❓ Câu 10: *"Tại sao tăng số client $K=5 \to 10$ mà thời gian tổng `Wall-Clock` lại không tăng nhiều (thậm chí IID FedAvg giảm từ `1,874s` xuống `1,726s`), trong khi $\alpha=0.1$ lại bị chậm?"*
* **Gợi ý trả lời:**
  > *"Dạ có hai cơ chế vận hành trái chiều nhau thể hiện rõ trong Bảng Thời gian (Slide 10):
  > 1. **Phân tải dữ liệu khi tăng $K$:** Do tổng `3.07M` mẫu được chia nhỏ hơn, mỗi client ở $K=10$ train ít batch hơn một nửa (`client_train_time` giảm **51.8%** ở IID và **54.3%** ở $\alpha=1.0$), giúp bù đắp phần chi phí điều phối gRPC tăng thêm khi $K \le 10$.
  > 2. **Hiệu ứng Straggler ở Non-IID ($\alpha=0.1$):** Khi chia Dirichlet $\alpha=0.1$, client lớn nhất có **`1,157,111`** mẫu train trong khi client nhỏ nhất chỉ có **`3,565`** mẫu (lệch **`324.58:1`**). Cơ chế đồng bộ của Flower buộc Server phải chờ nút chậm nhất xong mới aggregation, nên `Max Client` dài gấp **`2.13x`** trung bình mạng ở $K=5$ và **`2.64x`** ở $K=10$. Ngoài ra, `FedProx` chậm hơn `FedAvg` khoảng **`20.9% – 64.3%`** do chi phí tính chuẩn $L_2$ giữa $\mathbf{w}$ và $\mathbf{w}_t$ trên mỗi mini-batch."*

---

### Nhóm D — Giới hạn Kỹ thuật, Triển khai Thực tế & Tính Thống kê

#### ❓ Câu 11: *"Hệ thống bỏ lọt tới ~99% tấn công `Web-based` trong kịch bản phân tán (`0.85%` E2, `0.00%` $\alpha=0.1$), vậy giá trị thực tế nằm ở đâu và khắc phục thế nào?"*
* **Gợi ý trả lời:**
  > *"Dạ em xin nhìn nhận thẳng: với cấu hình FL tổng hợp phẳng không trọng số hiện tại, mô hình không phù hợp để phát hiện các tấn công tầng ứng dụng ít mẫu như `Web-based`. Nguyên nhân đến từ hai yếu tố đã đo chứng:
  > 1. **Giới hạn đặc trưng đầu vào:** Bộ `39` thuộc tính thống kê luồng L3/L4 của CICIoT2023 không phản ánh nội dung payload HTTP/HTTPS; ngay cả bản tập trung `E1_unweighted` cũng chỉ đạt `2.15%` Web Recall.
  > 2. **Cơ chế trung bình $n_k/N$:** Các nút nắm dữ liệu Web (`C4` chỉ `0.17%` mẫu mạng) bị lấn át hoàn toàn khi gộp toàn cục.
  >
  > Do đó, giá trị thực nghiệm hiện tại của prototype tập trung vào nhóm tấn công lưu lượng và botnet phổ biến (`Mirai 99.69%` F1, `DDoS 91.27%`, `Spoofing 85.32%`) với độ trễ CPU thấp (`15.95 us/flow`), và để xử lý `Web-based` cần kết hợp tái cân bằng lớp/cá nhân hóa tầng đầu ra (`Decoupled FL`) hoặc bổ sung đặc trưng tầng ứng dụng ở giai đoạn phát triển tiếp theo ạ."*

---

#### ❓ Câu 12: *"Tại sao toàn bộ thí nghiệm phân tán mới chạy 1 hạt giống (`seed=42`) trên 1 tập dữ liệu `CICIoT2023`, và chưa xét tấn công đầu độc (`Byzantine`)?"*
* **Gợi ý trả lời:**
  > *"Dạ cả ba điểm này đều được em thừa nhận minh bạch ở phần **Giới hạn Kỹ thuật** (Chương IV, V và Slide 12):
  > 1. **Về 1 seed (`seed=42`):** Mỗi kịch bản gRPC 10 vòng mất `27–48 phút` chạy thực tế nên xuyên suốt **38 kịch bản FL**, em cố định `seed=42` để đảm bảo tính tái lập và so sánh đồng nhất (chỉ nhóm `Local-Only` báo cáo `mean ± std` trên 5 clients). Việc chạy lặp `3` seeds cho nhóm đối chứng trọng yếu ($\alpha=0.1$) sẽ là bước bắt buộc nếu phát triển thành bài báo tạp chí.
  > 2. **Về Single-Dataset Bias:** CICIoT2023 là bộ dữ liệu lớn thu thập từ 105 thiết bị IoT thực tế (`5.11M` flows sử dụng); kiểm thử chéo trên `TON_IoT` hoặc `Edge-IIoTset` là hướng mở rộng tiếp nối.
  > 3. **Về Byzantine / Poisoning:** Phạm vi khóa luận tập trung vào **lệch thống kê Non-IID** (giả định client trung thực); tuy nhiên mã nguồn đã tách lớp trừu tượng và khai báo sẵn cấu hình cho `FedMedian` và `FedTrimmedMean` trong `src/utils/config.py` để phục vụ các thử nghiệm kháng đầu độc sau này."*

---

#### ❓ Câu 13: *"Các thành phần gRPC, FedAvg/FedProx hay phân vùng Dirichlet đều có sẵn trong Flower — vậy đề tài tự xây được gì và khác gì so với dùng thẳng Flower?"*
* **Gợi ý trả lời (~30 giây, theo định vị [FL_IDS_vs_Flower.md](file:///home/quan/projects/FedLearning/FL_IDS_vs_Flower.md)):**
  > *"Dạ em không cạnh tranh hay viết lại tầng lõi của Flower, mà **dùng Flower làm nền tảng thực thi** (gRPC, vòng round, strategy `FedAvg`/`FedProx`) — tương tự như xây một benchmark/testbed chuyên ngành trên PyTorch ạ.
  >
  > Trên nền Flower đó, đề tài tự xây **4 phần mà Flower không cung cấp sẵn** cho bài toán IDS IoT:
  > 1. **Pipeline dữ liệu CICIoT2023 không rò rỉ:** ánh xạ 8 lớp, tách cố định `60/10/30` và chỉ fit `RobustScaler` trên tập train $60\%$.
  > 2. **Giao thức đánh giá & chẩn đoán chuyên biệt IDS:** theo dõi Macro-F1, Minority Recall, Drift $L_2$, đồng bộ giữa 44 kịch bản E0–E6 và tự động xuất **`Local–Global Class Gap Report`** ([`class_gap.py`](file:///home/quan/projects/FedLearning/src/evaluation/class_gap.py)) để cảnh báo các client nhỏ như `C4` đạt Recall cục bộ cao nhưng bị trọng số $n_k/N$ làm suy giảm toàn cục.
  > 3. **Điều phối tái lập từ file cấu hình (`YAML/JSON`):** nạp qua `ExperimentConfig.load()`, hỗ trợ cả chế độ `grpc` lẫn `in_process` và tự tổng hợp `mean ± std` khi chạy nhiều seed qua [`scripts/run_experiment.py`](file:///home/quan/projects/FedLearning/scripts/run_experiment.py) (`configs/demo_noniid_class_gap.yaml`).
  > 4. **Phát hiện thực nghiệm có đối chứng:** tách 2 tầng suy giảm `E1_balanced -> E1_unweighted -> E2`, chứng minh `Local Illusion` ($94.85\%$ vs $26.88\%$), hiệu ứng $\mu \ge 0.01$ và benchmark tài nguyên CPU đơn luồng."*

---

## 3. Quy tắc Trả lời Nhanh Trước Hội đồng

1. **Nghe hết câu hỏi — không ngắt lời Thầy/Cô**, ghi vội từ khóa trọng tâm (ví dụ: *lệch loss, C4, Straggler, RAM 541 MB, Web-based*).
2. **Xác nhận đúng & thừa nhận thẳng nếu câu hỏi đánh đúng vào giới hạn đề tài**, sau đó mới dẫn số liệu giải thích cơ chế hoặc hướng xử lý (`E1_unweighted`, `Decoupled FL`).
3. **Nói bằng số liệu cụ thể thay cho tính từ chung chung:** Ví dụ thay vì *"FL hiệu quả hơn hẳn"*, hãy nói *"Ở $\alpha=0.1$, FedProx $\mu=0.001$ đạt `57.42%` Macro-F1, cao hơn `+30.54%` so với trung bình Local-Only (`26.88%`)"*.

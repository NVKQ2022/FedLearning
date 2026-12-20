# Kế hoạch hoàn thiện khóa luận: Prototype đánh giá Federated Learning cho IoT IDS

## 1. Định vị đề tài

**Tên định hướng:** Xây dựng và đánh giá prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu non-IID.

**Mục tiêu chính:** Xây dựng một prototype có thể cấu hình, chạy, theo dõi, so sánh và tái lập các thí nghiệm Federated Learning (FL). Đây là khóa luận theo hướng **xây dựng hệ thống và đánh giá thực nghiệm**, không bắt buộc đề xuất thuật toán FL mới.

**Môi trường:** Google Colab, mô phỏng nhiều client bằng tiến trình/phần mềm. Không tuyên bố đã đánh giá hiệu năng trên thiết bị edge/IoT vật lý.

**Phạm vi cốt lõi:** CICIoT2023, MLP, Flower + PyTorch, centralized baseline, FedAvg và FedProx; dữ liệu IID và Dirichlet non-IID (α = 1.0, 0.5, 0.1); K = 5, 7, 10 clients. Các baseline hiện đại chủ yếu được so sánh ở phần tổng quan tài liệu; việc triển khai thêm là tùy chọn.

## 2. Ba đóng góp chính

1. **Prototype FL-IDS:** mô phỏng nhiều client, phân vùng dữ liệu IID/non-IID, huấn luyện FedAvg/FedProx, tổng hợp mô hình và thu thập kết quả.
2. **Nền tảng đánh giá có thể tái lập:** cấu hình thí nghiệm, theo dõi metrics, quản lý seed/checkpoint, xuất báo cáo và so sánh công bằng giữa các phương pháp.
3. **Phân tích thực nghiệm:** định lượng tác động của mức non-IID, hệ số proximal và số lượng client lên hiệu năng, convergence, minority-class recall và chi phí mô phỏng.

Các quan sát như *client drift*, *minority-class dilution*, hoặc FedProx làm giảm recall của lớp hiếm là **phát hiện trong quá trình đánh giá**, không phải vấn đề mà khóa luận bắt buộc phải đề xuất giải pháp mới.

## 3. Công việc cần làm tiếp theo

### P0: Bắt buộc

- [ ] **Khóa protocol dữ liệu:** tách train/validation/test trước các bước tiền xử lý có học thống kê; chỉ fit scaler trên train; partition chỉ trên train; không có dữ liệu test trong training.
- [ ] **Chọn mô hình bằng validation:** dùng validation để chọn μ, checkpoint và các hyperparameter. Không dùng holdout test để chọn mô hình, và không điều chỉnh thiết kế dựa trên việc liên tục xem kết quả test.
- [ ] **Experiment configuration:** mọi kịch bản được chạy từ file config thay vì sửa mã thủ công.
- [ ] **Experiment tracking:** lưu config, seed, thống kê partition, metrics từng round, checkpoint, runtime, communication bytes và phiên bản thư viện.
- [ ] **Automated evaluation:** một pipeline chung cho centralized, FedAvg, FedProx; tự tạo bảng, confusion matrix và convergence curves.
- [ ] **Chạy lặp lại:** tối thiểu 3 seed cho các cấu hình cốt lõi; báo từng seed và mean ± standard deviation.
- [ ] **Kiểm soát so sánh:** dùng cùng partition/seed/training budget; khi so centralized với FL, nêu rõ và đối chiếu loss/class weighting tương thích.
- [ ] **Tái lập trên Colab:** lưu kết quả/checkpoint định kỳ lên Google Drive, ghi runtime type, package versions và hướng dẫn chạy.
- [ ] **Chỉnh scope và claims:** mô tả đúng là simulation/process-based, không claim edge deployment, network latency thực hay energy consumption.

### P1: Nên làm

- [ ] Định lượng độ lệch dữ liệu mỗi client: số mẫu, label histogram, missing classes, chênh lệch client size.
- [ ] Vẽ validation Macro-F1/loss theo round; tăng số round có kiểm soát nếu 10 round chưa đủ quan sát xu hướng hội tụ.
- [ ] Báo cáo per-class precision/recall/F1, đặc biệt Web-based và Brute-force; kèm confusion matrix.
- [ ] Phân tích nguyên nhân khả dĩ của các phát hiện và kiểm tra qua nhiều seed hoặc đối chứng nhỏ.
- [ ] Chuẩn bị demo: chọn config → chạy thí nghiệm → xem metrics → xuất kết quả.

### P2: Tùy chọn, chỉ khi còn thời gian

- [ ] Implement **một** modern baseline như SCAFFOLD để mở rộng đối chứng về client drift.
- [ ] Thử một extension nhỏ (ví dụ class-aware head aggregation) và ablation, nhưng không cần để hoàn thành mục tiêu prototype.
- [ ] Thêm FedNova, FedLC/FedRS hoặc personalized FL ở mức literature review; không bắt buộc implement.
- [ ] Dataset thứ hai, client dropout, network emulation, edge hardware: future work.

## 4. Thiết kế prototype nên có

### 4.1 Các thành phần

1. **Dataset & Partition Manager:** load CICIoT2023, split train/validation/test, fit preprocessing trên train, tạo client partitions IID/Dirichlet, lưu thống kê phân bố.
2. **Experiment Config Manager:** quản lý thuật toán, α, K, μ, seed, rounds, epochs, batch size và metrics.
3. **FL Runner:** khởi chạy Flower simulation/process clients, training local MLP, aggregation FedAvg/FedProx.
4. **Metrics & Artifact Logger:** ghi lịch sử từng round, global/per-class metrics, drift, thời gian, byte truyền, checkpoint.
5. **Evaluation & Report Generator:** chọn checkpoint từ validation, final test sau khi khóa cấu hình, sinh bảng và biểu đồ.

### 4.2 Ví dụ cấu hình

```yaml
experiment:
  name: severe_non_iid
  seed: 42

dataset:
  name: CICIoT2023
  partition: dirichlet
  alpha: 0.1

federated:
  algorithm: fedprox
  clients: 5
  rounds: 20
  local_epochs: 2
  mu: 0.001

evaluation:
  checkpoint_metric: validation_macro_f1
  metrics:
    - accuracy
    - macro_f1
    - minority_recall
    - client_drift
```

*Đây là cấu hình minh họa, không phải xác nhận các giá trị đã được tối ưu.*

## 5. Ma trận thực nghiệm tối giản

| Nhóm | Thuật toán | Phân bố | K | Seeds | Mục đích |
|---|---|---|---:|---:|---|
| Centralized | MLP | Global train | — | 3 | Mốc so sánh và kiểm tra protocol |
| Core 1 | FedAvg, FedProx | IID | 5 | 3 | Đối chứng khi dữ liệu đồng nhất |
| Core 2 | FedAvg, FedProx | α = 1.0 | 5 | 3 | Non-IID nhẹ |
| Core 3 | FedAvg, FedProx | α = 0.5 | 5 | 3 | Non-IID trung bình |
| Core 4 | FedAvg, FedProx | α = 0.1 | 5 | 3 | Non-IID mạnh |
| Client scale | FedAvg, FedProx | α = 0.1 | 7, 10 | 3 | Ảnh hưởng số client |
| Optional | SCAFFOLD | α = 0.1 | 5 | 3 | Baseline hiện đại |

Ưu tiên **ít cấu hình nhưng nhiều seed và protocol sạch** thay vì tăng số lượng kịch bản không được kiểm chứng. Giữ cùng ngân sách huấn luyện và các biến kiểm soát khi so sánh. Nếu không đủ Colab, giảm số cấu hình phụ trước khi giảm tính hợp lệ của các thí nghiệm chính.

### Metrics

- **Chính:** Macro-F1, per-class F1/recall, minority recall, confusion matrix.
- **Bổ sung:** accuracy, balanced accuracy, validation convergence, client drift, số byte cập nhật mô hình, runtime đo trên Colab.
- **Báo cáo:** từng seed, mean ± std; chỉ đưa ra kết luận nhất quán nếu các lần chạy hỗ trợ. Không suy diễn statistical significance từ 3 seed.

## 6. Research Questions

### RQ1. Dữ liệu non-IID ảnh hưởng thế nào đến FL-IDS?

So sánh IID và α = 1.0, 0.5, 0.1. Phân tích Macro-F1, convergence, minority recall và client drift. **Đóng góp:** định lượng ảnh hưởng của data heterogeneity trong phạm vi CICIoT2023 + MLP.

### RQ2. FedProx có cải thiện FedAvg trong môi trường non-IID không?

So sánh cùng điều kiện, thử các μ đã định trước và chọn bằng validation. Phân tích trade-off giữa giảm drift và khả năng phân loại lớp hiếm. Không kết luận FedProx luôn tốt hơn.

### RQ3. Số lượng client ảnh hưởng thế nào đến kết quả?

So sánh K = 5, 7, 10 với cùng protocol; đánh giá Macro-F1, chênh lệch dữ liệu giữa clients, communication bytes và minority recall.

### RQ4. Prototype có hỗ trợ đánh giá FL một cách hệ thống và tái lập không?

Chứng minh có thể chạy từ config, tái tạo partition bằng seed, thu metrics nhất quán, so sánh công bằng và xuất artifacts. Đây là RQ gắn trực tiếp với **giá trị xây dựng hệ thống** của khóa luận.

## 7. Trình bày các phát hiện ngoài dự kiến

Không bắt buộc sửa thuật toán. Mỗi phát hiện nên theo cấu trúc:

1. **Observation:** hiện tượng quan sát được, kèm bảng/biểu đồ.
2. **Hypothesis:** cơ chế khả dĩ, ví dụ sample-weighted aggregation có thể làm giảm ảnh hưởng client nhỏ.
3. **Evidence:** so sánh local/global model, trọng số client, phân bố nhãn, recall và các seed.
4. **Discussion:** điều gì kết quả hỗ trợ và điều gì chưa thể kết luận.
5. **Limitation/Future Work:** kiểm chứng thêm hoặc đề xuất hướng nghiên cứu sau.

**Ví dụ:** client nhỏ nhận diện tốt lớp Web-based cục bộ nhưng global model nhận diện kém. Đây là dấu hiệu cần phân tích về *minority-client dilution*, **chưa đủ chứng minh aggregation là nguyên nhân duy nhất** nếu chưa có đối chứng.

## 8. Literature baselines

| Phương pháp | Vai trò | Có cần implement? |
|---|---|---|
| FedAvg | Aggregation cơ sở | Có |
| FedProx | Proximal regularization cho heterogeneity | Có |
| SCAFFOLD | Control variates giảm client drift | Tùy chọn, ưu tiên cao nhất nếu mở rộng |
| FedNova | Objective inconsistency do local update không đều | Không |
| FedLC / FedRS | Label skew và classifier bias | Không |
| FedPer / FedRep | Personalized FL | Không |

Không so sánh trực tiếp số accuracy từ các paper khác với kết quả của mình nếu dataset, model và protocol không đồng nhất. Chỉ đối chiếu mục tiêu, giả định, cơ chế và phạm vi áp dụng.

## 9. Giới hạn và cách viết claim

**Có thể kết luận:** hành vi của FedAvg/FedProx trong mô phỏng nhiều client trên Colab; tác động của partition non-IID; kết quả trên CICIoT2023/MLP; thời gian chạy và communication bytes trong implementation cụ thể.

**Không nên kết luận:** hiệu năng trên IoT edge thực, network latency/jitter thực, tiết kiệm năng lượng, real distributed scalability, privacy guarantee hay tính tổng quát trên mọi mạng IoT.

**Đoạn đề xuất cho đề cương:**

> Nghiên cứu xây dựng prototype FL-IDS trong môi trường Google Colab, sử dụng nhiều client giả lập để thực hiện các thí nghiệm có kiểm soát. Mục tiêu là đánh giá khả năng cấu hình, thực thi và tái lập thí nghiệm, đồng thời phân tích hành vi của FedAvg và FedProx dưới các mức độ không đồng nhất dữ liệu khác nhau. Nghiên cứu không đánh giá trực tiếp hiệu năng triển khai trên thiết bị IoT/edge vật lý hoặc hạ tầng mạng phân tán thực tế.

## 10. Roadmap triển khai

| Giai đoạn | Việc thực hiện | Sản phẩm đầu ra |
|---|---|---|
| 1 | Chuẩn hóa experiment config | Config và runner chạy thống nhất |
| 2 | Sửa split, preprocessing và checkpoint selection | Protocol không có test leakage |
| 3 | Hoàn thiện tracking/artifacts | Log, checkpoint, partition stats |
| 4 | Chạy core matrix với 3 seed | Bảng mean/std và convergence |
| 5 | Trả lời RQ1–RQ4 | Results + Discussion có bằng chứng |
| 6 | Viết limitations và future work | Claims đúng phạm vi simulation |
| 7 | Chuẩn bị demo và hướng dẫn tái lập | Notebook, config, report, README |

## 11. Tiêu chí hoàn thành

- [ ] Prototype chạy được từ config mà không cần sửa code cho mỗi kịch bản.
- [ ] Dữ liệu train/validation/test tách biệt; model selection không dùng test.
- [ ] Có logging và artifacts đầy đủ để kiểm tra và chạy lại.
- [ ] FedAvg/FedProx được so sánh trên cùng điều kiện.
- [ ] Các thí nghiệm chính có ít nhất 3 seed và mean ± std.
- [ ] Có bảng/biểu đồ trả lời rõ RQ1–RQ4.
- [ ] Các phát hiện được phân biệt giữa quan sát, giả thuyết và kết luận được hỗ trợ.
- [ ] Giới hạn Colab simulation được công bố minh bạch.
- [ ] Có demo và hướng dẫn tái lập.

## 12. Tài liệu nền tảng tham khảo

- McMahan et al. (2017), *Communication-Efficient Learning of Deep Networks from Decentralized Data* (FedAvg): https://proceedings.mlr.press/v54/mcmahan17a.html
- Li et al. (2020), *Federated Optimization in Heterogeneous Networks* (FedProx): https://proceedings.mlsys.org/paper_files/paper/2020/hash/1f5fe83998a09396ebe6477d9475ba0c-Abstract.html
- Karimireddy et al. (2020), *SCAFFOLD: Stochastic Controlled Averaging for Federated Learning*: https://proceedings.mlr.press/v119/karimireddy20a.html
- Wang et al. (2020), *Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization* (FedNova): https://proceedings.neurips.cc/paper/2020/hash/564127c03caab942e503ee6f810f54fd-Abstract.html
- Zhang et al. (2022), *Federated Learning with Label Distribution Skew via Logits Calibration* (FedLC): https://proceedings.mlr.press/v162/zhang22p.html

---

**Kết luận:** Khóa luận không cần chứng minh một thuật toán mới. Giá trị chính là một **prototype đánh giá FL có hệ thống, công bằng và tái lập**, cùng các phân tích thực nghiệm có căn cứ. Ưu tiên sửa evaluation protocol, hoàn thiện tracking/config và chạy lại core experiments với nhiều seed trước khi mở rộng thuật toán.

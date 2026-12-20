# Cheatsheet 01: Giải thích Toàn bộ Công thức của 6 Mô-đun (Bản Dễ Hiểu)

> Mục tiêu: giúp bạn đọc hiểu **mọi công thức** trong báo cáo mà **không cần giỏi toán**, bằng cách nói nôm na + gắn ví dụ số cụ thể tính nhẩm được ngay.

---

## Nền chung trước khi vào 6 mô-đun: `FedAvg`

$$\mathbf{w}^{(t+1)} = \sum_{k \in \mathcal{S}_t} \frac{n_k}{\sum_{j \in \mathcal{S}_t} n_j}\,\mathbf{w}_k^{(t+1)}$$

- **Hiểu nôm na:** Server lấy **trung bình có trọng số** mô hình của các client gửi về. Client nào có **nhiều dữ liệu hơn** thì tiếng nói **nặng ký hơn**.
- **Ký hiệu dễ hiểu:**
  - $\mathbf{w}^{(t+1)}$: mô hình chung mới sau vòng $t$.
  - $\mathbf{w}_k^{(t+1)}$: mô hình riêng mà client $k$ vừa học xong.
  - $n_k$: số dòng dữ liệu client $k$ đang cầm.
  - $\mathcal{S}_t$: danh sách các client tham gia vòng $t$.
- **Ví dụ số:** Có 2 client:
  - Client A có `80` dòng dữ liệu, trọng số ra `10`.
  - Client B có `20` dòng dữ liệu, trọng số ra `0`.
  - Mô hình chung mới $= \frac{80}{100}\times 10 + \frac{20}{100}\times 0 = \mathbf{8}$.
  - *Điểm yếu lộ ra ở đây:* nếu Client B giữ toàn bộ tấn công hiếm (`MITM`), tiếng nói của B chỉ chiếm `20%` nên dễ bị A “át mất” (**Local–Global Class Gap**).

---

## Mô-đun 1: Statistical Heterogeneity (Chia dữ liệu giữa các client)

### 1.1. `IIDDistribution` — Chia đều có phân tầng
$$\bigl|\mathcal{D}_k \cap \mathcal{I}_c\bigr| \in \left\{\left\lfloor \frac{|\mathcal{I}_c|}{K} \right\rfloor,\, \left\lceil \frac{|\mathcal{I}_c|}{K} \right\rceil\right\}$$
- **Hiểu nôm na:** Có bao nhiêu mẫu của từng loại tấn công thì **chia đều cho tất cả client**.
- **Ký hiệu:** $|\mathcal{I}_c|$ là số mẫu của lớp $c$; $K$ là số client; $|\mathcal{D}_k \cap \mathcal{I}_c|$ là số mẫu lớp $c$ mà client $k$ nhận được; $\lfloor \cdot \rfloor$ là làm tròn xuống, $\lceil \cdot \rceil$ là làm tròn lên.
- **Ví dụ số:** Lớp `MITM` có `102` mẫu, chia cho `K = 5` client $\rightarrow$ mỗi client nhận `20` hoặc `21` mẫu.

### 1.2. `DirichletDistribution` — Chia lệch ngẫu nhiên
$$\mathbf{p}_c = (p_{c,1}, \dots, p_{c,K}) \sim \text{Dir}_K(\alpha \cdot \mathbf{1}_K)$$
- **Hiểu nôm na:** Máy quay xổ số ra một bộ tỷ lệ chia (tổng bằng `100%`) cho từng lớp tấn công.
- **Ký hiệu:** $\mathbf{p}_c$ là bộ tỷ lệ chia lớp $c$ cho $K$ client; **$\alpha$** là “nút vặn độ lệch”:
  - $\alpha$ **càng lớn** (ví dụ `10`): chia càng đều (gần IID).
  - $\alpha = 0.5$: lệch vừa.
  - $\alpha = 0.1$: lệch rất nặng (nhiều client gần như chỉ thấy 1–2 lớp).
- **Ví dụ số ($\alpha = 0.1$, $K=3$):** Lớp `DDoS` có thể quay ra `(0.90, 0.08, 0.02)` $\rightarrow$ client 0 ôm gần hết, client 2 gần như không thấy `DDoS`.

**Điều kiện sàn mẫu tối thiểu đi kèm:**
$$\min_{k} |\mathcal{D}_k| \ge n_{\min}, \qquad n_{\min} = \min\!\left(100,\, \max\!\left(1,\, \left\lfloor \frac{N_{\text{train}}}{5K} \right\rfloor\right)\right)$$
- **Hiểu nôm na:** Nếu bốc ngẫu nhiên mà lỡ có client nhận ít hơn `n_min` mẫu (dễ lỗi khi train hoặc tách val), máy **bốc lại** (tối đa `50` lần).
- **Ví dụ số:** Có `N_train = 36,000` dòng và `K = 5` client $\rightarrow$ `36000 / 25 = 1440`, lấy `min(100, 1440) = 100` $\rightarrow$ bắt buộc mọi client có ít nhất `100` dòng.

### 1.3. `LabelShardDistribution` — Ép mỗi client chỉ cầm vài lớp
$$m_{\text{eff}} = \min\!\Bigl(|\mathcal{C}|,\, \max\!\bigl(m,\, \lceil |\mathcal{C}|/K \rceil\bigr)\Bigr)$$
- **Hiểu nôm na:** Ta muốn mỗi client chỉ giữ `m` lớp (ví dụ `2`), nhưng tự động nâng lên vừa đủ để **không có lớp nào bị bỏ rơi**.
- **Ví dụ số:** Dataset có `15` lớp, `K = 5` client, bạn đặt `m = 2`. Nếu ai cũng chỉ giữ `2` lớp thì tối đa chỉ phủ được `10` lớp (mất `5` lớp!). Công thức tự tính `ceil(15/5) = 3` $\rightarrow$ nâng thành `m_eff = 3` lớp/client để đủ cả `15` lớp.

---

## Mô-đun 2: Systems Heterogeneity (Giả lập máy mạnh/yếu & mạng nhanh/chậm)

### 2.1. Công thức tính thời gian kiểu FedScale
$$T_{\text{comp}}^{(k,t)} = t_{\text{train}}^{(k,t)} \cdot \max\!\left(1,\, \frac{c_{\text{ref}}}{c_k}\right)$$
$$T_{\text{comm}}^{(k,t)} = \max\!\left(0,\, \frac{\text{RTT}_k + \delta_{\text{jit}}^{(k,t)}}{1000}\right) + \frac{8 \cdot S_{\text{payload}}^{(k,t)}}{\text{BW}_k \cdot 10^6 \cdot (1 - p_k)}$$
$$T_{\text{total}}^{(k,t)} = T_{\text{comp}}^{(k,t)} + T_{\text{comm}}^{(k,t)}$$

- **Hiểu nôm na:** Tổng thời gian một client xong vòng = **thời gian máy tự train** (`T_comp`) + **thời gian gửi mô hình qua mạng** (`T_comm`).
- **Từng ký hiệu dễ hiểu:**
  - $t_{\text{train}}$: thời gian PyTorch chạy **thật** trên máy bạn (giây).
  - $c_{\text{ref}} / c_k$: nếu máy giả lập yếu gấp đôi máy chuẩn ($c_k = 0.5, c_{\text{ref}} = 1.0$) thì nhân thời gian lên **2 lần**.
  - $\text{RTT}_k$ (ms) và $\delta_{\text{jit}}$ (ms): độ trễ mạng + dao động ngẫu nhiên (chia `1000` để đổi từ ms sang giây).
  - $8 \cdot S_{\text{payload}}$: đổi dung lượng file mô hình từ **byte** sang **bit** (`1 byte = 8 bit`).
  - $\text{BW}_k \cdot 10^6$: đổi băng thông từ **Mbps** sang **bit/giây**.
  - $p_k = \min(0.95,\, p_{\text{loss},k}/100)$: xác suất mất gói. Mất gói càng nhiều thì mẫu số $(1 - p_k)$ càng nhỏ $\rightarrow$ truyền càng lâu. Chặn tối đa `0.95` để **không bao giờ chia cho 0**.
- **Ví dụ số:** File mô hình nặng `50,000 byte` (`= 400,000 bit`), mạng `1 Mbps` (`1,000,000 bit/s`), `RTT = 100 ms`, không mất gói ($p_k = 0$):
  $$T_{\text{comm}} = \frac{100}{1000} + \frac{400{,}000}{1{,}000{,}000} = 0.1 + 0.4 = \mathbf{0.5\text{ giây}}.$$

### 2.2. Thành phần nền dùng kèm: `FedProx` (của Flower, không phải thuật toán riêng của Mô-đun 2)
$$\min_{\mathbf{w}} \; F_k(\mathbf{w}) + \frac{\mu}{2}\,\bigl\|\mathbf{w} - \mathbf{w}^{(t)}\bigr\|_2^2$$
- **Hiểu nôm na:** Client vẫn học dữ liệu riêng của mình ($F_k$), **nhưng bị buộc thêm “dây thun”** ($\frac{\mu}{2}\|\mathbf{w}-\mathbf{w}^{(t)}\|^2$) kéo về gần mô hình chung để đừng chạy lạc quá xa.
- **Ký hiệu:** $\mu$ là độ cứng của “dây thun” ($\mu = 0$ là không buộc dây = `FedAvg`; $\mu$ lớn quá thì client bị kìm chặt, khó học mới).

---

## Mô-đun 3: Communication Efficiency (Nén mô hình cho nhẹ)

$$S_{\text{payload}}^{(k,t)} = \sum_{l=1}^{L} b_l \cdot |\mathbf{w}_l|$$
- **Hiểu nôm na:** Dung lượng gửi lên = cộng dung lượng của tất cả các tầng ($L$ tầng); mỗi tầng bằng **số con số trong tầng đó** $\times$ **số byte dùng cho mỗi con số**.
- **So sánh 3 thiết lập:**
  - **`NoOpCompressor` (`FP32`):** $b_l = 4\text{ byte}$ cho mọi tầng (gửi nguyên gốc).
  - **`FP16Compressor` (`FP16`):** $b_l = 2\text{ byte}$ cho mọi tầng $\rightarrow$ **giảm đúng một nửa (`50%`)**.
  - **`LayerAdaptiveQuantizer` (rút gọn từ FedFQ):**
    $$b_l = \begin{cases} 2\text{ byte (FP16)}, & \text{ndim}(\mathbf{w}_l) \ge 2 \text{ và } |\mathbf{w}_l| \ge N_{\min} \\ 4\text{ byte (FP32)}, & \text{ngược lại} \end{cases}$$
    - **Hiểu nôm na:** Ma trận lớn (nhiều chiều & nhiều số, từ `16` phần tử trở lên) thì ép xuống `2 byte` cho nhẹ; còn mấy vector 1 chiều nhỏ xíu nhưng nhạy cảm (`bias`, `LayerNorm`, `GroupNorm`) thì giữ nguyên `4 byte` cho mô hình đỡ bị sai số.
- **Ví dụ số:** Mô hình có `100,000` số trong ma trận lớn và `2,000` số trong `bias/LayerNorm`:
  - `NoOp`: $102{,}000 \times 4 = 408{,}000\text{ B}$.
  - `FP16`: $102{,}000 \times 2 = 204{,}000\text{ B}$ (giảm `50.0%`).
  - `LayerAdaptive`: $100{,}000 \times 2 + 2{,}000 \times 4 = 208{,}000\text{ B}$ (giảm `49.0%`, giữ an toàn cho `bias/LayerNorm`).

---

## Mô-đun 4: Stragglers & Client Participation (Nút chậm & tham gia vòng)

### 4.1. Thời gian chờ vòng đồng bộ
$$T_{\text{round}}^{(t)} = \max_{k \in \mathcal{S}_t} T_{\text{total}}^{(k,t)}$$
- **Hiểu nôm na:** Cả lớp nộp bài xong mới được chấm $\rightarrow$ tốc độ vòng bị **kéo theo bạn nộp chậm nhất**.

### 4.2. `DeadlineDropPolicy` — Cắt bạn nộp trễ (ý tưởng FedCS)
$$\mathcal{S}_t^{\text{kept}} = \bigl\{k \in \mathcal{S}_t \;\big|\; T_{\text{total}}^{(k,t)} \le T_{\text{deadline}}\bigr\}$$
- **Hiểu nôm na:** Ai xong **kịp hạn chót** (`T_deadline`) thì giữ lại chấm; ai trễ hơn thì **loại khỏi vòng này** (`n_k = 0`).
- **Ví dụ số:** `T_deadline = 5.0 s`. 4 client mất `[1.2, 1.8, 2.5, 8.0] s` $\rightarrow$ client thứ 4 (`8.0 s > 5.0 s`) bị loại. Vòng nhanh hơn nhưng nếu client đó giữ lớp tấn công hiếm thì mô hình dễ bỏ sót lớp đó (**selection bias**).

### 4.3. `fraction_fit` — Tham gia bán phần (tham số sẵn của Flower)
$$|\mathcal{S}_t| = \max\!\bigl(m_{\text{fit}},\, \lfloor \texttt{fraction\_fit} \cdot K \rfloor\bigr)$$
- **Hiểu nôm na:** Mỗi vòng chỉ bốc ngẫu nhiên một phần client đang online để train (nhưng không ít hơn `m_fit`).
- **Ví dụ số:** `K = 25`, `fraction_fit = 0.4`, `m_fit = 2` $\rightarrow$ mỗi vòng chọn `10` client.

---

## Mô-đun 5: Security (Đầu độc mô hình & phòng thủ)

### 5.1. `SignFlipAttack` — Tấn công lật ngược dấu
$$\mathbf{w}'_k = \mathbf{w}^{(t)} - s \cdot \bigl(\mathbf{w}_k^{(t+1)} - \mathbf{w}^{(t)}\bigr)$$
- **Hiểu nôm na:** Nếu học đúng thì mô hình tiến lên **+2**, kẻ tấn công **đảo dấu** thành **-2** (hoặc **-4** nếu `scale = 2`) để kéo mô hình đi ngược lại!
- **Ví dụ số:** Mô hình cũ `g = 10`. Client học đúng ra `w = 12` (tức tăng `+2`). Với `scale = 2.0`:
  $$w' = 10 - 2 \times (12 - 10) = 10 - 4 = \mathbf{6}.$$

### 5.2. `FedMedian` — Lấy số ở giữa (trung vị)
$$w_j^{(t+1)} = \operatorname{median}_{k \in \mathcal{S}_t^{\text{valid}}}\!\left(w'_{k,j}\right)$$
- **Hiểu nôm na:** Xếp giá trị của các client từ nhỏ đến lớn rồi **chọn đúng số đứng giữa**. Một vài số phá hoại cực lớn hoặc cực nhỏ sẽ bị bỏ qua hoàn toàn.
- **Ví dụ số (5 client, 1 kẻ phá):** `[12, 12, 13, 12, -50]` $\rightarrow$ xếp lại `[-50, 12, 12, 12, 13]` $\rightarrow$ số giữa là **`12`** (kẻ phá `-50` vô tác dụng!).
- **Khi nào sụp đổ?** Khi số kẻ phá **$\ge 50\%$** (ví dụ 3/5 client phá): `[-50, -50, -50, 12, 13]` $\rightarrow$ số giữa bị kéo thành **`-50`**!

### 5.3. `FedTrimmedAvg` — Cắt 2 đầu rồi lấy trung bình
$$w_j^{(t+1)} = \frac{1}{m - 2r} \sum_{i = r + 1}^{m - r} w'_{(i),j}, \qquad r = \lfloor \beta m \rfloor$$
- **Hiểu nôm na:** Xếp tăng dần, **chém bỏ `r` số nhỏ nhất và `r` số lớn nhất**, rồi mới cộng trung bình các số ở giữa.
- **Ví dụ số (5 client, bỏ 1 đầu nhỏ & 1 đầu lớn):** `[-50, 11, 12, 13, 99]` $\rightarrow$ bỏ `-50` và `99`, lấy trung bình `(11 + 12 + 13) / 3 = 12`.

---

## Mô-đun 6: Privacy Protection (Bảo vệ riêng tư bằng nhiễu Gaussian)

### 6.1. `GaussianDP` — Cắt độ lớn + cộng nhiễu
$$\tilde{\mathbf{w}}_k = \mathbf{w}^{(t)} + \gamma_k\,\Delta\mathbf{w}_k + \boldsymbol{\xi}_k, \qquad \gamma_k = \min\!\left(1,\, \frac{C_t}{\|\Delta\mathbf{w}_k\|_2}\right), \qquad \boldsymbol{\xi}_k \sim \mathcal{N}\!\left(\mathbf{0},\, (\sigma C_t)^2 \mathbf{I}\right)$$
- **Hiểu nôm na:** Làm 2 bước cho phần client vừa học được ($\Delta\mathbf{w}_k$):
  1. **Cắt bớt nếu quá lớn (clipping):** không cho client thay đổi quá dài hơn ngưỡng `C_t` (nhân hệ số thu nhỏ $\gamma_k \le 1$; nếu $\Delta\mathbf{w}_k = 0$ thì giữ $\gamma_k = 1$).
  2. **Pha thêm nhiễu ngẫu nhiên (`ξ_k`):** để máy chủ không đoán ngược lại được dữ liệu gốc của client. Độ nhiễu tỷ lệ với `σ × C_t`.
- **Ví dụ số:** Giả sử độ dài cập nhật `||Δw|| = 4.0`, ngưỡng cắt `C = 1.0`, `σ = 0.1`:
  - $\gamma_k = \min(1, 1/4) = \mathbf{0.25}$ (thu nhỏ vector lại 4 lần cho vừa `1.0`).
  - Độ lệch chuẩn nhiễu $= 0.1 \times 1.0 = \mathbf{0.1}$.

### 6.2. `AdaptiveGaussianClippingDP` — Tự chỉnh ngưỡng cắt `C_t`
$$C_{t+1} = \operatorname{clip}_{[C_{\min},\, C_{\max}]}\!\left((1 - \eta)\, C_t + \eta\, \text{Quantile}_q\bigl(\{\|\Delta\mathbf{w}\|_2\}\bigr)\right)$$
- **Hiểu nôm na:** Thay vì khóa cứng `C`, ngưỡng cắt sẽ **trượt từ từ** về phía mức độ dài cập nhật phổ biến (`Quantile_q`) và luôn nằm trong khoảng an toàn `[C_min, C_max]`.
- **Ví dụ số:** Đang có `C_t = 1.0`, `η = 0.2`, trung vị (`q = 0.5`) độ dài các lần trước là `2.0`, khoảng an toàn `[0.1, 10.0]`:
  $$C_{t+1} = (1 - 0.2)\times 1.0 + 0.2\times 2.0 = 0.8 + 0.4 = \mathbf{1.2}.$$
- **Đánh đổi:** `σ` càng cao $\rightarrow$ riêng tư càng tốt nhưng độ chính xác (`Macro-F1`) càng giảm.

---

## Bảng nhớ nhanh trong 10 giây

| Mô-đun | Câu thần chú nhớ ngay |
| :--- | :--- |
| **Nền `FedAvg`** | Nhiều dữ liệu hơn $\rightarrow$ tiếng nói nặng ký hơn. |
| **1. Statistical Het.** | `IID` chia đều; `Dirichlet` chia lệch theo $\alpha$ (có sàn $n_{\min}$); `LabelShard` ép giữ $m_{\text{eff}}$ lớp. |
| **2. Systems Het.** | Tổng giờ = giờ máy train + giờ gửi mạng (đổi byte sang bit, chia băng thông). |
| **3. Comm. Efficiency** | `FP32` = 4 B; `FP16` = 2 B (giảm 50%); `LayerAdaptive` = nén ma trận lớn, giữ `FP32` cho tầng nhỏ. |
| **4. Stragglers** | Ai quá hạn chót `deadline_sec` thì bị loại; `fraction_fit` chọn ngẫu nhiên một phần client. |
| **5. Security** | `SignFlip` đảo dấu độ lệch; `FedMedian` lấy số giữa; `FedTrimmedAvg` cắt 2 đầu rồi trung bình. |
| **6. Privacy** | `GaussianDP` = cắt dài ($\le C$) + rắc nhiễu ($\sigma C$); `AGC-DP` = tự trượt $C$ từ từ. |

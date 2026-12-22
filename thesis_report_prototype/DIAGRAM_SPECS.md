# Diagram Specifications — FL-IoT-IDS Prototype

Tài liệu này chứa **3 bản đặc tả (spec) + prompt sẵn để copy** đưa cho bất kỳ AI vẽ sơ đồ nào (Draw.io AI, Mermaid, Figma AI, Nano Banana, ChatGPT, Claude, v.v.) tạo ra đúng **3 hình kiến trúc chính** khớp 1-to-1 với Chương III của khóa luận.

---

## Quy chuẩn hình ảnh chung (áp dụng cho cả 3 hình)
- **Phong cách:** Vector học thuật tối giản (academic IEEE/thesis diagram), nền trắng (`#FFFFFF`), góc bo nhẹ, đường viền mảnh (`1.5px`), **không hiệu ứng 3D, không đổ bóng nặng, không chữ thừa**.
- **Tỷ lệ:** Ngang `16:9` (hoặc ~`1600×900 px` / `SVG` / `300 DPI PNG`), đủ khoảng trắng để chèn vào giấy A4 rõ chữ.
- **Quy tắc ít chữ:** Mỗi hộp tối đa **2 dòng ngắn** (tên thành phần + 1 ghi chú ngắn nếu cần). Không viết cả câu văn dài trong hộp.
- **Bảng màu thống nhất:**
  - Navy (`#183A66`): Khung chính / Tiêu đề / Server
  - Blue (`#2980B9`): Tầng Lõi mô phỏng / Dữ liệu sạch
  - Green (`#27AE60`): Nhóm mô-đun **Giải pháp** (`Communication`, `Privacy`)
  - Orange (`#D35400`): Nhóm mô-đun **Kết hợp Sự cố + Xử lý** (`Stragglers`, `Security`)
  - Teal/Slate (`#546E7A`): Nhóm mô-đun **Môi trường nền** (`Statistical Het.`, `Systems Het.`)
  - Soft Gray (`#F4F6F9`): Nền nhóm/layer
  - Red dashed (`#C0392B`): Ranh giới chống rò rỉ / loại bỏ (drop)

---

## Spec 1: `fig_arch_overview` — Kiến trúc Tổng quan 4 Tầng & Khung 6 Mô-đun (2–2–2)

### Mục tiêu
Giúp người đọc nhìn **1 cái hiểu ngay**: hệ thống có 4 tầng rõ ràng, chạy trên 1 engine duy nhất (Flower Ray VCE + FedScale), và 6 mô-đun chia thành 3 cặp `2–2–2`.

### Thành phần & Bố cục (từ trên xuống dưới)
1. **Layer 1 — Control & Observation (Nền xám nhạt, viền Navy):**
   - `YAML / JSON Config` (khóa `seed`)
   - `FastAPI Web UI` (chạy & lọc kịch bản)
   - `Telemetry & Class Gap` (metrics, alerts)
2. **Layer 2 — Zero-Leakage Data Layer (Nền xanh nhạt, viền Blue):**
   - `3 IoT Datasets` (`CICIoT2023`, `Edge-IIoTset`, `TON_IoT`)
   - `60 / 10 / 30 Split` (fit scaler trên Train 60%)
   - `Module 1 Partitioning` (`IID` / `Dirichlet` / `LabelShard`)
3. **Layer 3 — Unified FL Simulation Engine (Nền xanh đậm nhạt, viền Navy — tâm điểm):**
   - Trái: `Flower Server` + `TrackingStrategyWrapper` (`FedAvg`, `FedProx`, `FedMedian`, `FedTrimmedAvg`)
   - Phải: `Ray VCE Actor Pool` (ảo hóa `K` client trên CPU) + `PyTorch Local Training` + `FedScale Timing Model`
   - Mũi tên 2 chiều giữa Server và Ray VCE: `Global Weights` $\downarrow$ / `Client Updates` $\uparrow$
4. **Layer 4 — Pluggable 6-Module Ecosystem (`FLModules`, NoOp-by-Default):** Chia làm **3 cụm ngang rõ ràng (`2–2–2`)**:
   - **Cụm 1 (Slate — Environment Simulation):**
     - `M1: Statistical Het.` (`IID`, `Dirichlet`, `LabelShard`)
     - `M2: Systems Het.` (`client_profiles`, FedScale)
   - **Cụm 2 (Orange — Hybrid: Issue + Mitigation):**
     - `M4: Stragglers` (`DeadlineDropPolicy`, `fraction_fit`)
     - `M5: Security` (`SignFlipAttack` + `FedMedian`/`TrimmedAvg`)
   - **Cụm 3 (Green — Plug-in Solutions):**
     - `M3: Communication` (`FP16`, `LayerAdaptive`)
     - `M6: Privacy` (`GaussianDP`, `AGC-DP`)

### Prompt copy-paste cho AI vẽ ảnh
```text
Create a clean, minimal, IEEE-style academic software architecture diagram on a pure white background (16:9 landscape, vector flat design, no 3D, no clutter, short labels only).

Title: "FL-IoT-IDS Prototype — 4-Layer Architecture & 6-Module Ecosystem"

Draw 4 stacked horizontal layers from top to bottom with clear thin arrows connecting them:
1. Top layer "1. Control & Observation" (soft gray box, navy border): 3 small boxes — "YAML/JSON Config (seed lock)", "FastAPI Web UI", "Telemetry & Class Gap".
2. Second layer "2. Zero-Leakage Data Pipeline" (pale blue border): 3 boxes left-to-right — "Datasets (CICIoT2023 / Edge-IIoTset / TON_IoT)" -> "Stratified Split (60/10/30, Train-only Fit)" -> "Clean Client Partitions".
3. Third layer "3. Unified FL Simulation Engine" (prominent navy border): 2 connected blocks — "Flower Server + Tracking Wrapper (FedAvg / FedProx / FedMedian / FedTrimmedAvg)" with bidirectional arrows to "Ray VCE Actor Pool (PyTorch CPU + FedScale Timing)".
4. Bottom layer "4. Pluggable Modules (FLModules, NoOp-by-Default)" split into 3 side-by-side color-coded groups (2-2-2 taxonomy):
   - Group A "Environment Simulation" (slate gray): "M1: Statistical Het. (IID / Dirichlet / LabelShard)", "M2: Systems Het. (client_profiles + FedScale)".
   - Group B "Hybrid: Issue + Policy" (orange): "M4: Stragglers (DeadlineDrop / fraction_fit)", "M5: Security (SignFlip / FedMedian / TrimmedAvg)".
   - Group C "Plug-in Solutions" (green): "M3: Communication (FP16 / LayerAdaptive)", "M6: Privacy (GaussianDP / AGC-DP)".

Connect Layer 4 upward with dashed arrows into Layer 3 to show plug-in hooks. Keep typography crisp sans-serif, balanced spacing, and zero paragraph text.
```

---

## Spec 2: `fig_arch_round_lifecycle` — Chu trình Thực thi 1 Vòng FL (Chuỗi Hook 6 Trạm)

### Mục tiêu
Giúp người đọc thấy **đúng thứ tự nhân quả** trong `FedScaleClientAdapter.fit(...)`: nén xong mới tính thời gian mạng, tính thời gian mạng xong mới kiểm tra hạn chót rớt vòng!

### Thành phần & Bố cục (trái $\rightarrow$ phải, có nhánh vòng về Server)
1. **Đầu vòng (Trái, Navy):** `Server Broadcast` (`w^(t)`, `config`).
2. **Chuỗi 6 trạm bên trong khung đứt nét `Client Adapter (Ray VCE Worker)`:**
   - **Trạm 1 (Blue):** `1. Local Train` (`PyTorch`, đo `t_train` & `peak_rss`)
   - **Trạm 2 (Orange):** `2. Security Hook` (`SignFlipAttack` nếu `id ∈ M`)
   - **Trạm 3 (Green):** `3. Privacy Hook` (`GaussianDP` / `AGC-DP`)
   - **Trạm 4 (Green):** `4. Compression` (`FP16` / `LayerAdaptive` $\rightarrow$ `S_payload`)
   - **Trạm 5 (Slate):** `5. FedScale Timing` (`T_comp + T_comm` + `OOM flag`)
   - **Trạm 6 (Orange):** `6. Straggler Gate` (`T_total > deadline?`)
3. **Nhánh rẽ sau Trạm 6:**
   - Mũi tên **Đỏ đứt nét xuống dưới:** `Drop (n_k = 0)` $\rightarrow$ ghi vào `dropped_ratio`
   - Mũi tên **Xanh liền đi tiếp:** `Kept Update (w_k, n_k)` $\rightarrow$ **`Server Aggregation`** (`FedAvg` / `FedProx` / `FedMedian` / `FedTrimmedAvg`)
4. **Hộp Telemetry bên phải / dưới Server:**
   - `Central Val Eval (10%)` + `Telemetry Log` (`Macro-F1`, `Drift L2`, `Upload MB`, `P95/Avg`, `Class Gap`)
5. **Mũi tên phản hồi vòng lại Trái:** `Next Round: w^(t+1)`.

### Prompt copy-paste cho AI vẽ ảnh
```text
Create a crisp, minimal horizontal flowchart diagram on a white background (16:9 landscape, flat academic vector style, no clutter, concise labels).

Title: "FL Round Lifecycle — Deterministic 6-Step Client Hook Chain"

Left box (navy): "Server Broadcast (w^t)" -> arrow into a large dashed rounded container labeled "FedScaleClientAdapter (Ray VCE Worker)" containing 6 sequential boxes left-to-right connected by arrows:
1. "1. Local Train" (blue) — subtitle: "PyTorch, t_train, RSS"
2. "2. Security" (orange) — subtitle: "SignFlipAttack"
3. "3. Privacy" (green) — subtitle: "GaussianDP / AGC-DP"
4. "4. Compression" (green) — subtitle: "FP16 / LayerAdaptive -> S_payload"
5. "5. FedScale Timing" (slate) — subtitle: "T_comp + T_comm, OOM"
6. "6. Deadline Gate" (orange) — diamond/box: "T_total > T_deadline?"

From Step 6:
- Red dashed arrow downward labeled "Yes: Dropped (n_k = 0)" -> small pill "dropped_ratio".
- Solid arrow right labeled "No: Kept" -> "Server Aggregation" (navy box, subtitle: "FedAvg / FedProx / FedMedian / FedTrimmedAvg").

Below "Server Aggregation", connect to "Central Eval & Telemetry" (gray box: "Val 10%, Macro-F1, Drift L2, Upload MB, P95/Avg, Class Gap").
Draw a clean return arrow along the top from "Server Aggregation" back to "Server Broadcast (w^t)" labeled "Next Round: w^(t+1)".

Use clean sans-serif font, generous whitespace, and zero long sentences.
```

---

## Spec 3: `fig_arch_data_pipeline` — Đường ống Tiền xử lý Chống Rò rỉ (`60 / 10 / 30`)

### Mục tiêu
Chứng minh trực quan nguyên tắc **Zero-Leakage** — mọi bộ biến đổi (`Imputer`, `RobustScaler`, `One-Hot`) chỉ được `.fit()` **duy nhất trên tập Train 60%**, tuyệt đối không đụng Val 10% hay Test 30%.

### Thành phần & Bố cục (trái $\rightarrow$ phải, 4 cột)
1. **Cột 1 — Raw Data (Gray):**
   - `CICIoT2023 (5.11M)`
   - `Edge-IIoTset (157.8k)`
   - `TON_IoT (211.0k)`
2. **Cột 2 — Cleaning & Stratified Split (Blue):**
   - `Drop Leakage Columns` (`IP`, `port`, `timestamp`, `payload`, `aux label`)
   - `Stratified Split (Seed Lock)` tách thành **3 nhánh ngang song song**:
     - **Nhánh trên (60%):** `Train (60%)`
     - **Nhánh giữa (10%):** `Server Val (10%)`
     - **Nhánh dưới (30%, viền đỏ đứt nét):** `Sealed Test (30%)`
3. **Cột 3 — Isolated Fitting (Blue đậm + mũi tên nét đứt chỉ hướng `transform only`):**
   - **Chỉ nhánh Train 60%** đi qua hộp **`Fit + Transform`** (`Median Imputer`, `RobustScaler`, `One-Hot Vocab`).
   - Từ hộp đó kéo 2 mũi tên đứt nét xuống nhánh Val 10% và Test 30% ghi nhãn **`transform only (no fit)`**.
4. **Cột 4 — Downstream Targets (Navy):**
   - Nhánh Train 60% $\rightarrow$ `M1 Partitioner` (`IID` / `Dirichlet` / `LabelShard`) $\rightarrow$ `K Clients` (`Client 0 .. K-1`)
   - Nhánh Server Val 10% $\rightarrow$ `Server Per-Round Eval`
   - Nhánh Sealed Test 30% (biểu tượng ổ khóa nhỏ) $\rightarrow$ `Final Holdout Eval`

### Prompt copy-paste cho AI vẽ ảnh
```text
Create a clean, minimal left-to-right data pipeline diagram on a pure white background (16:9 landscape, academic vector flat style, concise labels only).

Title: "Zero-Leakage Tabular Data Pipeline (60 / 10 / 30 Split)"

4 columns from left to right:
1. "Raw Datasets" (gray stacked boxes): "CICIoT2023 (5.11M)", "Edge-IIoTset (157.8k)", "TON_IoT (211.0k)".
2. "Clean & Split" (blue box): "Drop Leakage Cols (IP, time, payload, aux label)" -> "Stratified Split (Seed Lock)" splitting into 3 horizontal tracks:
   - Top track: "Train (60%)" (blue)
   - Middle track: "Server Val (10%)" (slate)
   - Bottom track: "Sealed Test (30%)" (red dashed border)
3. "Isolated Preprocessing":
   - On the Top (Train) track only: solid box "FIT + transform" (Median Imputer, RobustScaler, One-Hot).
   - On Middle (Val) and Bottom (Test) tracks: lighter boxes "transform only".
   - Draw thin vertical dashed arrows from "FIT + transform" down to both "transform only" boxes labeled "frozen params (no fit!)".
4. "Model Destinations" (navy boxes):
   - Train -> "M1 Partition (IID / Dirichlet / LabelShard)" -> "K Isolated Clients"
   - Val -> "Server Round Eval"
   - Test -> "Final Holdout Eval (Locked)"

Add a subtle red vertical dashed divider line before Val/Test preprocessing labeled "Zero-Leakage Boundary". Keep font crisp sans-serif with generous padding.
```

---

## Gợi ý khi bạn dùng các spec này với AI khác
- **Nếu dùng AI vẽ SVG / sơ đồ kỹ thuật** (Claude, ChatGPT, Draw.io AI, Mermaid): dán nguyên phần **Prompt copy-paste** và yêu cầu xuất **`SVG`** (sắc nét vô hạn khi chèn vào LaTeX/PDF, không mờ).
- **Nếu dùng AI tạo ảnh** (Nano Banana / Midjourney / GPT Image): yêu cầu xuất **`PNG 16:9 nền trắng`** rồi chép đè vào `thesis_report_prototype/figures/` đúng tên file:
  - `fig_arch_overview.png`
  - `fig_arch_round_lifecycle.png`
  - `fig_arch_data_pipeline.png`

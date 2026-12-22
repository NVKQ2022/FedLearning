# 🔍 Local–Global Class Gap Diagnostic Report: `m3_03_layer_adaptive`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **13** (Vòng cuối `Round 8`: **2** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | **51.22%** | 0.00% | **+51.22** |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **50.00%** | 0.00% | **+50.00** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 81.39% | 6.20% | +75.19 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 85.50% | 0.05% | +85.45 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 74.75% | 6.20% | +68.55 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 65.16% | 6.20% | +58.96 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 65.31% | 0.00% | +65.31 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 92.36% | 0.05% | +92.31 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 74.42% | 0.40% | +74.02 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 80.19% | 0.40% | +79.79 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 91.02% | 0.40% | +90.62 pp |
| 6 | Client 2 | `mitm` | 13.94% | 1.99% | 50.00% | 0.00% | +50.00 pp |
| 6 | Client 4 | `mitm` | 25.44% | 0.62% | 52.17% | 0.00% | +52.17 pp |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 99.32% | 99.40% | -0.08 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 86.40% | 87.90% | -1.50 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.98% | 88.00% | +9.98 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 90.62% | 82.10% | +8.52 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 95.66% | 97.14% | -1.48 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 90.90% | 92.05% | -1.15 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.79% | 96.95% | +0.84 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 69.09% | 73.80% | -4.71 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 68.33% | 89.35% | -21.02 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.73% | 99.40% | +0.33 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 83.30% | 87.90% | -4.60 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 88.00% | +12.00 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 35.29% | 82.10% | -46.81 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 93.40% | 97.14% | -3.74 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 95.30% | 92.05% | +3.25 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 98.48% | 96.95% | +1.53 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 66.25% | 73.80% | -7.55 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 88.09% | 89.35% | -1.26 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.40% | -99.40 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 89.43% | 87.90% | +1.53 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.99% | 88.00% | +9.99 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 79.30% | 82.10% | -2.80 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp | ⚠️ ALERT |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 87.06% | 97.14% | -10.08 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 94.11% | 92.05% | +2.06 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 89.64% | 96.95% | -7.31 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 94.50% | 73.80% | +20.70 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 77.44% | 89.35% | -11.91 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.84% | 99.40% | +0.44 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 87.90% | -87.90 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 87.57% | 88.00% | -0.43 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 94.80% | 82.10% | +12.70 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.50% | 97.14% | +1.36 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 59.85% | 92.05% | -32.20 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 88.64% | 96.95% | -8.31 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 73.80% | -73.80 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 88.58% | 89.35% | -0.77 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.08% | 99.40% | -0.32 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 92.16% | 87.90% | +4.25 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 88.00% | -0.20 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 82.10% | -82.10 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 93.39% | 97.14% | -3.75 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 92.05% | -13.04 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 97.29% | 96.95% | +0.34 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 95.18% | 73.80% | +21.38 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 70.10% | 89.35% | -19.25 pp | OK |

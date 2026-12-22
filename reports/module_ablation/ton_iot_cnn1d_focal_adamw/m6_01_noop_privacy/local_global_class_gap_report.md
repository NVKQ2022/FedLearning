# 🔍 Local–Global Class Gap Diagnostic Report: `m1_03_dirichlet_a05`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **9** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **50.00%** | 0.00% | **+50.00** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `dos` | 27.09% | 23.46% | 96.91% | 0.50% | +96.41 pp |
| 1 | Client 0 | `injection` | 27.09% | 19.45% | 91.59% | 15.55% | +76.04 pp |
| 1 | Client 2 | `dos` | 13.94% | 16.94% | 89.68% | 0.50% | +89.18 pp |
| 1 | Client 2 | `injection` | 13.94% | 7.62% | 75.48% | 15.55% | +59.93 pp |
| 1 | Client 3 | `dos` | 19.46% | 3.07% | 83.62% | 0.50% | +83.12 pp |
| 1 | Client 3 | `injection` | 19.46% | 15.70% | 90.81% | 15.55% | +75.26 pp |
| 6 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |
| 7 | Client 4 | `mitm` | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 99.15% | -0.92 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 81.30% | 86.55% | -5.25 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.44% | 94.10% | +3.34 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 93.06% | 84.80% | +8.26 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 96.62% | 97.34% | -0.72 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 85.90% | 80.25% | +5.65 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.79% | 95.95% | +1.84 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 63.64% | 65.40% | -1.76 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 68.33% | 90.90% | -22.57 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 84.72% | 86.55% | -1.83 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 94.10% | +5.90 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 0.00% | 84.80% | -84.80 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 94.64% | 97.34% | -2.70 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 89.46% | 80.25% | +9.21 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 94.22% | 95.95% | -1.73 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 58.75% | 65.40% | -6.65 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 93.41% | 90.90% | +2.51 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 87.24% | 86.55% | +0.69 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.99% | 94.10% | +3.89 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 89.17% | 84.80% | +4.37 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 36.59% | 0.00% | +36.59 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 87.56% | 97.34% | -9.78 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 88.35% | 80.25% | +8.10 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 87.84% | 95.95% | -8.11 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 95.75% | 65.40% | +30.35 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 89.56% | 90.90% | -1.34 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.84% | 99.15% | +0.69 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.55% | -86.55 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 90.40% | 94.10% | -3.70 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 91.92% | 84.80% | +7.12 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.75% | 97.34% | +1.41 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 36.50% | 80.25% | -43.75 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 88.64% | 95.95% | -7.31 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 50.00% | 65.40% | -15.40 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 93.37% | 90.90% | +2.47 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 98.46% | 99.15% | -0.69 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 90.26% | 86.55% | +3.71 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 94.10% | -6.30 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 84.80% | -84.80 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 95.48% | 97.34% | -1.86 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 80.25% | 80.25% | -0.00 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 95.46% | 95.95% | -0.49 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 95.89% | 65.40% | +30.49 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 71.48% | 90.90% | -19.42 pp | OK |

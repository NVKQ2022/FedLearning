# 🔍 Local–Global Class Gap Diagnostic Report: `m1_02_dirichlet_a10`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **6** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `xss` | 20.56% | 5.13% | 50.83% | 5.50% | +45.33 pp |
| 1 | Client 1 | `ddos` | 15.06% | 16.06% | 59.38% | 0.95% | +58.43 pp |
| 1 | Client 2 | `xss` | 29.13% | 22.46% | 86.55% | 5.50% | +81.05 pp |
| 1 | Client 4 | `ddos` | 14.68% | 25.41% | 92.65% | 0.95% | +91.70 pp |
| 1 | Client 4 | `xss` | 14.68% | 7.58% | 52.58% | 5.50% | +47.08 pp |
| 6 | Client 3 | `mitm` | 20.57% | 1.04% | 52.38% | 0.96% | +51.42 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 429 | 20.56% | 6.99% | 98.83% | 99.15% | -0.32 pp | OK |
| Client 0 | `ddos` | 163 | 20.56% | 2.89% | 85.28% | 87.75% | -2.47 pp | OK |
| Client 0 | `dos` | 947 | 20.56% | 15.05% | 95.46% | 96.55% | -1.09 pp | OK |
| Client 0 | `injection` | 393 | 20.56% | 6.71% | 91.09% | 89.60% | +1.49 pp | OK |
| Client 0 | `normal` | 3135 | 20.56% | 51.09% | 97.99% | 94.92% | +3.07 pp | OK |
| Client 0 | `password` | 86 | 20.56% | 1.29% | 66.28% | 70.00% | -3.72 pp | OK |
| Client 0 | `ransomware` | 65 | 20.56% | 1.28% | 95.38% | 94.90% | +0.48 pp | OK |
| Client 0 | `scanning` | 557 | 20.56% | 9.56% | 89.23% | 86.20% | +3.03 pp | OK |
| Client 0 | `xss` | 301 | 20.56% | 5.13% | 83.72% | 86.00% | -2.28 pp | OK |
| Client 1 | `backdoor` | 182 | 15.06% | 4.09% | 97.25% | 99.15% | -1.90 pp | OK |
| Client 1 | `ddos` | 714 | 15.06% | 16.06% | 89.08% | 87.75% | +1.33 pp | OK |
| Client 1 | `dos` | 395 | 15.06% | 8.87% | 93.16% | 96.55% | -3.39 pp | OK |
| Client 1 | `injection` | 359 | 15.06% | 8.07% | 94.15% | 89.60% | +4.55 pp | OK |
| Client 1 | `mitm` | 37 | 15.06% | 0.84% | 10.81% | 1.92% | +8.89 pp | OK |
| Client 1 | `normal` | 1558 | 15.06% | 35.01% | 96.15% | 94.92% | +1.23 pp | OK |
| Client 1 | `password` | 191 | 15.06% | 4.28% | 73.82% | 70.00% | +3.82 pp | OK |
| Client 1 | `ransomware` | 321 | 15.06% | 7.22% | 91.90% | 94.90% | -3.00 pp | OK |
| Client 1 | `scanning` | 547 | 15.06% | 12.29% | 93.05% | 86.20% | +6.85 pp | OK |
| Client 1 | `xss` | 145 | 15.06% | 3.26% | 74.48% | 86.00% | -11.52 pp | OK |
| Client 2 | `backdoor` | 1373 | 29.13% | 15.95% | 99.42% | 99.15% | +0.27 pp | OK |
| Client 2 | `ddos` | 797 | 29.13% | 9.25% | 85.32% | 87.75% | -2.43 pp | OK |
| Client 2 | `dos` | 521 | 29.13% | 6.05% | 96.35% | 96.55% | -0.20 pp | OK |
| Client 2 | `injection` | 40 | 29.13% | 0.47% | 57.50% | 89.60% | -32.10 pp | OK |
| Client 2 | `mitm` | 8 | 29.13% | 0.09% | 0.00% | 1.92% | -1.92 pp | OK |
| Client 2 | `normal` | 1903 | 29.13% | 22.11% | 93.38% | 94.92% | -1.54 pp | OK |
| Client 2 | `password` | 48 | 29.13% | 0.56% | 68.75% | 70.00% | -1.25 pp | OK |
| Client 2 | `ransomware` | 1027 | 29.13% | 11.93% | 95.13% | 94.90% | +0.23 pp | OK |
| Client 2 | `scanning` | 958 | 29.13% | 11.13% | 88.94% | 86.20% | +2.74 pp | OK |
| Client 2 | `xss` | 1933 | 29.13% | 22.46% | 93.95% | 86.00% | +7.95 pp | OK |
| Client 3 | `backdoor` | 727 | 20.57% | 11.96% | 99.04% | 99.15% | -0.11 pp | OK |
| Client 3 | `ddos` | 12 | 20.57% | 0.19% | 41.67% | 87.75% | -46.08 pp | OK |
| Client 3 | `dos` | 800 | 20.57% | 13.17% | 96.75% | 96.55% | +0.20 pp | OK |
| Client 3 | `injection` | 1082 | 20.57% | 17.80% | 88.08% | 89.60% | -1.52 pp | OK |
| Client 3 | `mitm` | 63 | 20.57% | 1.04% | 44.44% | 1.92% | +42.52 pp | OK |
| Client 3 | `normal` | 412 | 20.57% | 6.77% | 94.17% | 94.92% | -0.75 pp | OK |
| Client 3 | `password` | 2217 | 20.57% | 36.47% | 91.61% | 70.00% | +21.61 pp | OK |
| Client 3 | `ransomware` | 522 | 20.57% | 8.58% | 97.70% | 94.90% | +2.80 pp | OK |
| Client 3 | `scanning` | 163 | 20.57% | 2.68% | 74.23% | 86.20% | -11.97 pp | OK |
| Client 3 | `xss` | 81 | 20.57% | 1.33% | 46.91% | 86.00% | -39.09 pp | OK |
| Client 4 | `backdoor` | 94 | 14.68% | 2.16% | 97.87% | 99.15% | -1.28 pp | OK |
| Client 4 | `ddos` | 1102 | 14.68% | 25.41% | 86.39% | 87.75% | -1.36 pp | OK |
| Client 4 | `dos` | 169 | 14.68% | 3.91% | 97.63% | 96.55% | +1.08 pp | OK |
| Client 4 | `injection` | 911 | 14.68% | 21.01% | 91.66% | 89.60% | +2.06 pp | OK |
| Client 4 | `mitm` | 37 | 14.68% | 0.86% | 27.03% | 1.92% | +25.10 pp | OK |
| Client 4 | `normal` | 24 | 14.68% | 0.56% | 91.67% | 94.92% | -3.25 pp | OK |
| Client 4 | `password` | 266 | 14.68% | 6.13% | 65.79% | 70.00% | -4.21 pp | OK |
| Client 4 | `ransomware` | 852 | 14.68% | 19.66% | 93.90% | 94.90% | -1.00 pp | OK |
| Client 4 | `scanning` | 552 | 14.68% | 12.73% | 94.02% | 86.20% | +7.82 pp | OK |
| Client 4 | `xss` | 329 | 14.68% | 7.58% | 81.16% | 86.00% | -4.84 pp | OK |

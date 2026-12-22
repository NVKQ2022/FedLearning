# 🔍 Local–Global Class Gap Diagnostic Report: `m2_03_fedprox_mu005`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **14** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `injection` | 27.09% | 19.45% | 80.86% | 16.40% | +64.46 pp |
| 1 | Client 1 | `ddos` | 14.07% | 13.54% | 54.35% | 0.90% | +53.45 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 93.32% | 0.90% | +92.42 pp |
| 1 | Client 2 | `injection` | 13.94% | 7.62% | 83.44% | 16.40% | +67.04 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 76.00% | 0.00% | +76.00 pp |
| 1 | Client 3 | `injection` | 19.46% | 15.70% | 85.27% | 16.40% | +68.87 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 68.43% | 0.90% | +67.53 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 82.63% | 0.00% | +82.63 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 92.83% | 1.00% | +91.83 pp |
| 2 | Client 2 | `scanning` | 13.94% | 9.71% | 76.75% | 0.00% | +76.75 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 58.60% | 1.00% | +57.60 pp |
| 2 | Client 4 | `scanning` | 25.44% | 30.10% | 92.27% | 0.00% | +92.27 pp |
| 3 | Client 2 | `scanning` | 13.94% | 9.71% | 81.25% | 3.65% | +77.60 pp |
| 3 | Client 4 | `scanning` | 25.44% | 30.10% | 91.07% | 3.65% | +87.42 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 99.15% | -0.92 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 60.91% | 64.60% | -3.69 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 95.47% | 87.55% | +7.92 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 91.39% | 61.00% | +30.39 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 89.29% | 89.28% | +0.01 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 69.88% | 71.70% | -1.82 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 96.52% | 90.65% | +5.87 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 29.09% | 54.55% | -25.46 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 56.60% | 83.35% | -26.75 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 87.92% | 64.60% | +23.32 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 87.55% | +12.45 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 0.00% | 61.00% | -61.00 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 71.13% | 89.28% | -18.15 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 72.08% | 71.70% | +0.38 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 91.19% | 90.65% | +0.54 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 38.75% | 54.55% | -15.80 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 81.16% | 83.35% | -2.19 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 91.86% | 64.60% | +27.26 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.85% | 87.55% | +10.30 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 55.73% | 61.00% | -5.27 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 12.20% | 0.00% | +12.20 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 58.21% | 89.28% | -31.07 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 92.06% | 71.70% | +20.36 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 60.81% | 90.65% | -29.84 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 90.00% | 54.55% | +35.45 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 60.10% | 83.35% | -23.25 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 64.60% | -64.60 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 83.62% | 87.55% | -3.93 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 93.91% | 61.00% | +32.91 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 97.64% | 89.28% | +8.36 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 36.50% | 71.70% | -35.20 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 54.55% | 90.65% | -36.10 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 54.55% | -54.55 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 77.01% | 83.35% | -6.34 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 89.89% | 64.60% | +25.29 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 87.55% | +0.25 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 33.33% | 61.00% | -27.67 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 88.50% | 89.28% | -0.78 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 75.31% | 71.70% | +3.61 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 75.08% | 90.65% | -15.57 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 88.91% | 54.55% | +34.36 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 24.40% | 83.35% | -58.95 pp | OK |

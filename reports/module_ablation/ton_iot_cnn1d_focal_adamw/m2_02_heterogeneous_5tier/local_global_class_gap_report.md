# 🔍 Local–Global Class Gap Diagnostic Report: `m2_02_heterogeneous_5tier`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **15** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 87.75% | 0.05% | +87.70 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 53.71% | 0.60% | +53.11 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 86.50% | 0.00% | +86.50 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 66.43% | 0.05% | +66.38 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 58.88% | 0.60% | +58.28 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 86.04% | 0.00% | +86.04 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 51.76% | 0.05% | +51.71 pp |
| 2 | Client 2 | `scanning` | 13.94% | 9.71% | 81.00% | 7.10% | +73.90 pp |
| 2 | Client 4 | `scanning` | 25.44% | 30.10% | 85.11% | 7.10% | +78.01 pp |
| 3 | Client 0 | `ddos` | 27.09% | 4.41% | 56.37% | 8.60% | +47.77 pp |
| 3 | Client 1 | `ddos` | 14.07% | 13.54% | 69.45% | 8.60% | +60.85 pp |
| 3 | Client 2 | `ddos` | 13.94% | 19.97% | 85.66% | 8.60% | +77.06 pp |
| 3 | Client 4 | `ddos` | 25.44% | 14.07% | 87.62% | 8.60% | +79.02 pp |
| 7 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |
| 7 | Client 4 | `mitm` | 25.44% | 0.62% | 52.17% | 0.00% | +52.17 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 99.15% | -0.92 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.99% | 86.00% | -1.01 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.55% | 91.50% | +6.05 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 92.68% | 85.70% | +6.98 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 95.27% | 96.00% | -0.73 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 81.16% | 90.95% | -9.79 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.15% | 96.40% | +0.75 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 50.91% | 68.25% | -17.34 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 66.57% | 91.25% | -24.68 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 84.01% | 86.00% | -1.99 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 85.71% | 91.50% | -5.79 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 35.29% | 85.70% | -50.41 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 92.99% | 96.00% | -3.01 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 89.89% | 90.95% | -1.06 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 98.18% | 96.40% | +1.78 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 57.50% | 68.25% | -10.75 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 86.71% | 91.25% | -4.54 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 86.88% | 86.00% | +0.88 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 91.50% | +6.21 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 83.44% | 85.70% | -2.26 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 39.02% | 0.00% | +39.02 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 79.10% | 96.00% | -16.90 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 94.75% | 90.95% | +3.80 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 84.68% | 96.40% | -11.72 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 93.75% | 68.25% | +25.50 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 78.11% | 91.25% | -13.14 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.00% | -86.00 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 80.79% | 91.50% | -10.71 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 92.14% | 85.70% | +6.44 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 97.86% | 96.00% | +1.86 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 16.06% | 90.95% | -74.89 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 75.00% | 96.40% | -21.40 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 68.25% | -68.25 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 93.23% | 91.25% | +1.98 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 89.41% | 86.00% | +3.41 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 91.50% | -3.70 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 11.11% | 85.70% | -74.59 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 43.48% | 0.00% | +43.48 pp | OK |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 88.50% | 96.00% | -7.50 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 90.95% | -11.94 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 93.71% | 96.40% | -2.69 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 91.60% | 68.25% | +23.35 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 80.76% | 91.25% | -10.49 pp | OK |

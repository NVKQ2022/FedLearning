# 🔍 Local–Global Class Gap Diagnostic Report: `m5_04_signflip_1of5_fedtrimmed`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **24** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `backdoor` | 27.09% | 9.20% | 51.22% | 0.00% | +51.22 pp |
| 1 | Client 0 | `password` | 27.09% | 13.73% | 52.78% | 19.75% | +33.03 pp |
| 1 | Client 1 | `backdoor` | 14.07% | 26.43% | 99.45% | 0.00% | +99.45 pp |
| 1 | Client 1 | `password` | 14.07% | 16.88% | 71.94% | 19.75% | +52.19 pp |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 72.25% | 0.00% | +72.25 pp |
| 1 | Client 2 | `password` | 13.94% | 18.97% | 80.54% | 19.75% | +60.79 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 87.75% | 18.60% | +69.15 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 55.56% | 0.00% | +55.56 pp |
| 1 | Client 3 | `backdoor` | 19.46% | 11.07% | 99.69% | 0.00% | +99.69 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 62.76% | 0.00% | +62.76 pp |
| 1 | Client 4 | `backdoor` | 25.44% | 4.32% | 99.69% | 0.00% | +99.69 pp |
| 1 | Client 4 | `password` | 25.44% | 1.07% | 75.31% | 19.75% | +55.56 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 86.21% | 18.60% | +67.61 pp |
| 2 | Client 0 | `backdoor` | 27.09% | 9.20% | 98.23% | 1.20% | +97.03 pp |
| 2 | Client 1 | `backdoor` | 14.07% | 26.43% | 99.45% | 1.20% | +98.25 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 66.07% | 0.00% | +66.07 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 91.13% | 0.00% | +91.13 pp |
| 2 | Client 3 | `backdoor` | 19.46% | 11.07% | 99.69% | 1.20% | +98.49 pp |
| 2 | Client 4 | `backdoor` | 25.44% | 4.32% | 99.69% | 1.20% | +98.49 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 87.15% | 0.00% | +87.15 pp |
| 3 | Client 0 | `ddos` | 27.09% | 4.41% | 51.27% | 11.65% | +39.62 pp |
| 3 | Client 1 | `ddos` | 14.07% | 13.54% | 82.77% | 11.65% | +71.12 pp |
| 3 | Client 2 | `ddos` | 13.94% | 19.97% | 84.69% | 11.65% | +73.04 pp |
| 3 | Client 4 | `ddos` | 25.44% | 14.07% | 73.82% | 11.65% | +62.17 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.37% | 99.15% | -0.78 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.99% | 84.95% | +0.04 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.50% | 96.75% | +0.75 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 93.77% | 91.85% | +1.92 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 95.56% | 96.92% | -1.36 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 64.42% | 79.70% | -15.28 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.15% | 91.90% | +5.25 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 60.00% | 72.10% | -12.10 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 71.85% | 91.40% | -19.55 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 83.84% | 84.95% | -1.11 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 96.75% | +3.25 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 29.41% | 91.85% | -62.44 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 94.23% | 96.92% | -2.69 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 78.77% | 79.70% | -0.93 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 93.92% | 91.90% | +2.02 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 61.25% | 72.10% | -10.85 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 93.06% | 91.40% | +1.66 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 87.36% | 84.95% | +2.41 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 96.75% | +0.96 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 87.58% | 91.85% | -4.27 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 48.78% | 0.96% | +47.82 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 85.07% | 96.92% | -11.85 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 90.91% | 79.70% | +11.21 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 84.68% | 91.90% | -7.22 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 91.25% | 72.10% | +19.15 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 86.03% | 91.40% | -5.37 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.84% | 99.15% | +0.69 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 25.00% | 84.95% | -59.95 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 90.40% | 96.75% | -6.35 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 92.03% | 91.85% | +0.18 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.88% | 96.92% | +1.96 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 53.28% | 79.70% | -26.42 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 68.18% | 91.90% | -23.72 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 72.10% | -72.10 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 92.95% | 91.40% | +1.55 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 90.08% | 84.95% | +5.13 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 96.75% | -8.95 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 91.85% | -91.85 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 39.13% | 0.96% | +38.17 pp | OK |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 92.55% | 96.92% | -4.37 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 75.31% | 79.70% | -4.39 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 92.12% | 91.90% | +0.22 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 96.60% | 72.10% | +24.50 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 73.54% | 91.40% | -17.86 pp | OK |

# 🔍 Local–Global Class Gap Diagnostic Report: `m4_03_partial_participation_06`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **11** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `injection` | 27.09% | 19.45% | 86.00% | 11.00% | +75.00 pp |
| 1 | Client 0 | `xss` | 27.09% | 4.26% | 50.15% | 0.00% | +50.15 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 68.29% | 15.55% | +52.74 pp |
| 1 | Client 2 | `injection` | 13.94% | 7.62% | 81.21% | 11.00% | +70.21 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 70.71% | 0.00% | +70.71 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 94.42% | 15.55% | +78.87 pp |
| 2 | Client 0 | `ddos` | 27.09% | 4.41% | 62.04% | 0.00% | +62.04 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 55.24% | 0.00% | +55.24 pp |
| 3 | Client 0 | `ddos` | 27.09% | 4.41% | 57.79% | 0.00% | +57.79 pp |
| 3 | Client 2 | `ddos` | 13.94% | 19.97% | 85.78% | 0.00% | +85.78 pp |
| 3 | Client 2 | `scanning` | 13.94% | 9.71% | 89.75% | 19.20% | +70.55 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 87.73% | 86.25% | +1.48 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 92.15% | +5.56 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 86.94% | 83.85% | +3.09 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 48.78% | 9.62% | +39.17 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 89.55% | 97.50% | -7.95 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 93.47% | 91.40% | +2.07 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 84.23% | 92.45% | -8.22 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 95.25% | 72.20% | +23.05 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 83.17% | 92.55% | -9.38 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 50.00% | 86.25% | -36.25 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 92.09% | 92.15% | -0.06 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 95.46% | 83.85% | +11.61 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 9.62% | -9.62 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.56% | 97.50% | +1.06 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 72.26% | 91.40% | -19.14 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 63.64% | 92.45% | -28.81 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 72.20% | -72.20 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 87.73% | 92.55% | -4.82 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 88.66% | 86.25% | +2.41 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 92.15% | -4.35 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 83.85% | -83.85 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 10.87% | 9.62% | +1.25 pp | OK |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 91.43% | 97.50% | -6.07 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 81.48% | 91.40% | -9.92 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 92.75% | 92.45% | +0.30 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 95.93% | 72.20% | +23.73 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 85.22% | 92.55% | -7.33 pp | OK |

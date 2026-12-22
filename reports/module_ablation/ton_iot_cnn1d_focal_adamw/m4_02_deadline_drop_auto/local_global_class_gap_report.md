# 🔍 Local–Global Class Gap Diagnostic Report: `m4_02_deadline_drop_auto`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **18** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | **51.22%** | 0.00% | **+51.22** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `ransomware` | 27.09% | 11.85% | 97.58% | 0.00% | +97.58 pp |
| 1 | Client 1 | `ransomware` | 14.07% | 7.92% | 73.25% | 0.00% | +73.25 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 92.59% | 0.00% | +92.59 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 86.75% | 0.00% | +86.75 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 57.66% | 0.00% | +57.66 pp |
| 1 | Client 4 | `ransomware` | 25.44% | 16.71% | 62.66% | 0.00% | +62.66 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 91.07% | 0.00% | +91.07 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 66.79% | 0.00% | +66.79 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 89.91% | 0.00% | +89.91 pp |
| 2 | Client 2 | `scanning` | 13.94% | 9.71% | 76.75% | 0.00% | +76.75 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 92.34% | 0.00% | +92.34 pp |
| 2 | Client 4 | `scanning` | 25.44% | 30.10% | 87.49% | 0.00% | +87.49 pp |
| 3 | Client 0 | `ddos` | 27.09% | 4.41% | 64.02% | 6.50% | +57.52 pp |
| 3 | Client 1 | `ddos` | 14.07% | 13.54% | 83.66% | 6.50% | +77.16 pp |
| 3 | Client 2 | `ddos` | 13.94% | 19.97% | 85.54% | 6.50% | +79.04 pp |
| 3 | Client 4 | `ddos` | 25.44% | 14.07% | 91.59% | 6.50% | +85.09 pp |
| 5 | Client 2 | `mitm` | 13.94% | 1.99% | 54.88% | 0.00% | +54.88 pp |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 99.15% | -0.92 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.99% | 86.35% | -1.36 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.60% | 96.50% | +1.10 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 93.77% | 89.15% | +4.62 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 91.41% | 95.70% | -4.29 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 89.54% | 90.25% | -0.71 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 96.52% | 95.65% | +0.87 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 70.91% | 68.05% | +2.86 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 69.21% | 86.65% | -17.44 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 86.50% | 86.35% | +0.15 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 96.50% | +3.50 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 29.41% | 89.15% | -59.74 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 95.46% | 95.70% | -0.24 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 93.59% | 90.25% | +3.34 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 93.62% | 95.65% | -2.03 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 67.50% | 68.05% | -0.55 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 81.62% | 86.65% | -5.03 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 87.24% | 86.35% | +0.89 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 96.50% | +1.21 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 88.85% | 89.15% | -0.30 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp | ⚠️ ALERT |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 82.59% | 95.70% | -13.11 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 92.57% | 90.25% | +2.32 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 70.72% | 95.65% | -24.93 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 95.75% | 68.05% | +27.70 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 73.57% | 86.65% | -13.08 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.35% | -86.35 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 89.83% | 96.50% | -6.67 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 91.58% | 89.15% | +2.43 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.82% | 95.70% | +3.12 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 70.07% | 90.25% | -20.18 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 79.55% | 95.65% | -16.10 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 68.05% | -68.05 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 90.41% | 86.65% | +3.76 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 98.46% | 99.15% | -0.69 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 89.98% | 86.35% | +3.63 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 96.50% | -8.70 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 89.15% | -89.15 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 10.87% | 0.00% | +10.87 pp | OK |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 96.88% | 95.70% | +1.18 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 90.25% | -11.24 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 91.48% | 95.65% | -4.17 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 94.34% | 68.05% | +26.29 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 69.42% | 86.65% | -17.23 pp | OK |

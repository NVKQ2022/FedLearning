# 🔍 Local–Global Class Gap Diagnostic Report: `m3_01_noop_fp32`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **12** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **54.35%** | 0.00% | **+54.35** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 87.75% | 0.20% | +87.55 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 54.68% | 0.40% | +54.28 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 84.25% | 0.20% | +84.05 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 61.62% | 0.20% | +61.42 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 66.71% | 0.20% | +66.51 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 72.31% | 0.40% | +71.91 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 89.79% | 0.20% | +89.59 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 84.72% | 3.15% | +81.57 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 91.01% | 3.15% | +87.86 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 91.49% | 3.15% | +88.34 pp |
| 7 | Client 4 | `mitm` | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 54.35% | 0.00% | +54.35 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 99.25% | -1.02 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.99% | 86.85% | -1.86 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.50% | 96.85% | +0.65 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 94.16% | 86.15% | +8.01 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 94.02% | 97.26% | -3.24 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 81.44% | 79.30% | +2.14 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 98.10% | 96.80% | +1.30 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 43.64% | 73.00% | -29.36 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 67.45% | 87.05% | -19.60 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.25% | +0.20 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 84.01% | 86.85% | -2.84 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 96.85% | +3.15 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 0.00% | 86.15% | -86.15 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 95.05% | 97.26% | -2.21 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 79.63% | 79.30% | +0.33 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 98.18% | 96.80% | +1.38 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 62.50% | 73.00% | -10.50 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 89.94% | 87.05% | +2.89 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.25% | -99.25 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 87.24% | 86.85% | +0.39 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 96.85% | +0.86 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 85.03% | 86.15% | -1.12 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 47.56% | 0.00% | +47.56 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 85.57% | 97.26% | -11.69 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 90.91% | 79.30% | +11.61 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 83.78% | 96.80% | -13.02 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 97.75% | 73.00% | +24.75 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 89.90% | 87.05% | +2.85 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.25% | +0.44 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.85% | -86.85 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 87.01% | 96.85% | -9.84 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 95.46% | 86.15% | +9.31 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.98% | 97.26% | +1.72 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 33.58% | 79.30% | -45.72 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 72.73% | 96.80% | -24.07 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 50.00% | 73.00% | -23.00 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 85.47% | 87.05% | -1.58 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 99.25% | +0.44 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 90.17% | 86.85% | +3.32 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 96.85% | -9.05 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 86.15% | -86.15 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 54.35% | 0.00% | +54.35 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 93.90% | 97.26% | -3.36 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 79.30% | -0.29 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 94.43% | 96.80% | -2.37 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 97.08% | 73.00% | +24.08 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 77.66% | 87.05% | -9.39 pp | OK |

# 🔍 Local–Global Class Gap Diagnostic Report: `m5_02_signflip_1of5_fedavg`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **18** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **50.00%** | 0.00% | **+50.00** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `password` | 27.09% | 13.73% | 70.25% | 0.05% | +70.20 pp |
| 1 | Client 1 | `password` | 14.07% | 16.88% | 71.65% | 0.05% | +71.60 pp |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 84.16% | 0.00% | +84.16 pp |
| 1 | Client 2 | `ddos` | 13.94% | 19.97% | 91.74% | 0.35% | +91.39 pp |
| 1 | Client 2 | `password` | 13.94% | 18.97% | 91.68% | 0.05% | +91.63 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 69.53% | 0.00% | +69.53 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 70.38% | 0.00% | +70.38 pp |
| 1 | Client 4 | `ddos` | 25.44% | 14.07% | 62.57% | 0.35% | +62.22 pp |
| 1 | Client 4 | `password` | 25.44% | 1.07% | 75.31% | 0.05% | +75.26 pp |
| 2 | Client 0 | `password` | 27.09% | 13.73% | 69.88% | 6.00% | +63.88 pp |
| 2 | Client 0 | `xss` | 27.09% | 4.26% | 56.89% | 0.00% | +56.89 pp |
| 2 | Client 1 | `password` | 14.07% | 16.88% | 71.65% | 6.00% | +65.65 pp |
| 2 | Client 1 | `xss` | 14.07% | 20.80% | 86.59% | 0.00% | +86.59 pp |
| 2 | Client 2 | `password` | 13.94% | 18.97% | 91.55% | 6.00% | +85.55 pp |
| 2 | Client 2 | `xss` | 13.94% | 14.41% | 68.01% | 0.00% | +68.01 pp |
| 2 | Client 3 | `xss` | 19.46% | 12.33% | 66.85% | 0.00% | +66.85 pp |
| 2 | Client 4 | `password` | 25.44% | 1.07% | 75.31% | 6.00% | +69.31 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.23% | 98.65% | -0.42 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 63.46% | 64.65% | -1.19 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.55% | 97.25% | +0.30 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 93.58% | 95.25% | -1.67 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 97.49% | 97.60% | -0.11 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 69.15% | 35.85% | +33.30 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.15% | 95.70% | +1.45 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 58.18% | 63.10% | -4.92 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 63.34% | 71.05% | -7.71 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 98.65% | +0.80 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 82.77% | 64.65% | +18.12 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 97.25% | +2.75 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 0.00% | 95.25% | -95.25 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 93.20% | 97.60% | -4.40 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 75.50% | 35.85% | +39.65 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 98.18% | 95.70% | +2.48 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 57.50% | 63.10% | -5.60 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 90.40% | 71.05% | +19.35 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 98.65% | -98.65 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 82.50% | 64.65% | +17.85 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 97.25% | +0.46 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 82.17% | 95.25% | -13.08 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 46.34% | 0.00% | +46.34 pp | OK |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 84.58% | 97.60% | -13.02 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 91.17% | 35.85% | +55.32 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 73.87% | 95.70% | -21.83 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 95.00% | 63.10% | +31.90 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 85.52% | 71.05% | +14.47 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 98.65% | +1.04 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 64.65% | -64.65 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 93.22% | 97.25% | -4.03 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 91.92% | 95.25% | -3.33 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 98.53% | 97.60% | +0.93 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 52.55% | 35.85% | +16.70 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 75.00% | 95.70% | -20.70 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 63.10% | -63.10 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 88.58% | 71.05% | +17.53 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.69% | 98.65% | +1.04 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 91.30% | 64.65% | +26.65 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 97.25% | -9.45 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 95.25% | -95.25 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 91.52% | 97.60% | -6.08 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 35.85% | +43.16 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 94.75% | 95.70% | -0.95 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 93.73% | 63.10% | +30.63 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 65.29% | 71.05% | -5.76 pp | OK |

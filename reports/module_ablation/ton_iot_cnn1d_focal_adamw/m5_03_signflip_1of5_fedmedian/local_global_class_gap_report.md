# 🔍 Local–Global Class Gap Diagnostic Report: `m5_03_signflip_1of5_fedmedian`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **17** (Vòng cuối `Round 8`: **2** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | **51.22%** | 6.73% | **+44.49** |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **52.17%** | 6.73% | **+45.44** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `backdoor` | 27.09% | 9.20% | 98.23% | 0.00% | +98.23 pp |
| 1 | Client 0 | `password` | 27.09% | 13.73% | 72.52% | 0.15% | +72.37 pp |
| 1 | Client 1 | `backdoor` | 14.07% | 26.43% | 99.45% | 0.00% | +99.45 pp |
| 1 | Client 1 | `password` | 14.07% | 16.88% | 71.79% | 0.15% | +71.64 pp |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 84.51% | 0.00% | +84.51 pp |
| 1 | Client 2 | `password` | 13.94% | 18.97% | 91.29% | 0.15% | +91.14 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 87.00% | 0.95% | +86.05 pp |
| 1 | Client 2 | `xss` | 13.94% | 14.41% | 50.17% | 0.00% | +50.17 pp |
| 1 | Client 3 | `backdoor` | 19.46% | 11.07% | 99.69% | 0.00% | +99.69 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 55.57% | 0.00% | +55.57 pp |
| 1 | Client 4 | `backdoor` | 25.44% | 4.32% | 99.38% | 0.00% | +99.38 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 93.02% | 0.95% | +92.07 pp |
| 5 | Client 4 | `mitm` | 25.44% | 0.62% | 52.17% | 0.96% | +51.21 pp |
| 6 | Client 2 | `mitm` | 13.94% | 1.99% | 50.00% | 13.46% | +36.54 pp |
| 6 | Client 4 | `mitm` | 25.44% | 0.62% | 54.35% | 13.46% | +40.89 pp |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 6.73% | +44.49 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 52.17% | 6.73% | +45.44 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 99.18% | 99.15% | +0.03 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.42% | 86.80% | -2.38 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.18% | 97.00% | +0.18 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 92.04% | 90.95% | +1.09 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 95.75% | 96.66% | -0.91 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 73.61% | 70.85% | +2.76 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.26% | 92.95% | +4.31 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 43.64% | 74.75% | -31.11 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 65.40% | 85.15% | -19.75 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.45% | 99.15% | +0.30 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 86.15% | 86.80% | -0.65 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 97.00% | +3.00 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 29.41% | 90.95% | -61.54 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 6.73% | -6.73 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 92.16% | 96.66% | -4.50 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 73.08% | 70.85% | +2.23 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 95.14% | 92.95% | +2.19 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 58.75% | 74.75% | -16.00 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 93.06% | 85.15% | +7.91 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 0.00% | 99.15% | -99.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 88.70% | 86.80% | +1.90 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 97.00% | +0.71 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 84.08% | 90.95% | -6.87 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 51.22% | 6.73% | +44.49 pp | ⚠️ ALERT |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 84.58% | 96.66% | -12.08 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 93.98% | 70.85% | +23.13 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 86.49% | 92.95% | -6.46 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 94.25% | 74.75% | +19.50 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 73.57% | 85.15% | -11.58 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.80% | -86.80 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 85.31% | 97.00% | -11.69 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 91.69% | 90.95% | +0.74 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 6.73% | -6.73 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 97.96% | 96.66% | +1.30 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 17.52% | 70.85% | -53.33 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 68.18% | 92.95% | -24.77 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 74.75% | -74.75 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 93.09% | 85.15% | +7.94 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 99.08% | 99.15% | -0.07 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 91.59% | 86.80% | +4.79 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 97.00% | -9.20 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 90.95% | -90.95 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 52.17% | 6.73% | +45.44 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 91.90% | 96.66% | -4.76 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 79.01% | 70.85% | +8.16 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 91.56% | 92.95% | -1.39 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 96.38% | 74.75% | +21.63 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 64.60% | 85.15% | -20.55 pp | OK |

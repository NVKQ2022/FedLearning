# 🔍 Local–Global Class Gap Diagnostic Report: `m3_02_fp16`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,182
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **13** (Vòng cuối `Round 8`: **2** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | **51.22%** | 0.00% | **+51.22** |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | **54.35%** | 0.00% | **+54.35** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `xss` | 14.07% | 20.80% | 68.90% | 0.00% | +68.90 pp |
| 1 | Client 2 | `scanning` | 13.94% | 9.71% | 81.50% | 0.10% | +81.40 pp |
| 1 | Client 3 | `xss` | 19.46% | 12.33% | 56.42% | 0.00% | +56.42 pp |
| 1 | Client 4 | `scanning` | 25.44% | 30.10% | 92.44% | 0.10% | +92.34 pp |
| 2 | Client 1 | `ddos` | 14.07% | 13.54% | 51.69% | 12.35% | +39.34 pp |
| 2 | Client 2 | `ddos` | 13.94% | 19.97% | 92.10% | 12.35% | +79.75 pp |
| 2 | Client 4 | `ddos` | 25.44% | 14.07% | 83.18% | 12.35% | +70.83 pp |
| 5 | Client 2 | `mitm` | 13.94% | 1.99% | 50.00% | 0.00% | +50.00 pp |
| 5 | Client 4 | `mitm` | 25.44% | 0.62% | 52.17% | 0.00% | +52.17 pp |
| 6 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |
| 6 | Client 4 | `mitm` | 25.44% | 0.62% | 54.35% | 0.00% | +54.35 pp |
| 8 | Client 2 | `mitm` | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp |
| 8 | Client 4 | `mitm` | 25.44% | 0.62% | 54.35% | 0.00% | +54.35 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 736 | 27.09% | 9.20% | 98.51% | 99.15% | -0.64 pp | OK |
| Client 0 | `ddos` | 353 | 27.09% | 4.41% | 84.70% | 86.20% | -1.50 pp | OK |
| Client 0 | `dos` | 1878 | 27.09% | 23.46% | 97.60% | 91.60% | +6.00 pp | OK |
| Client 0 | `injection` | 1557 | 27.09% | 19.45% | 92.23% | 85.15% | +7.08 pp | OK |
| Client 0 | `normal` | 1036 | 27.09% | 12.95% | 96.04% | 97.72% | -1.68 pp | OK |
| Client 0 | `password` | 1099 | 27.09% | 13.73% | 84.26% | 86.60% | -2.34 pp | OK |
| Client 0 | `ransomware` | 949 | 27.09% | 11.85% | 97.05% | 96.35% | +0.70 pp | OK |
| Client 0 | `scanning` | 55 | 27.09% | 0.68% | 52.73% | 67.15% | -14.42 pp | OK |
| Client 0 | `xss` | 341 | 27.09% | 4.26% | 73.31% | 92.80% | -19.49 pp | OK |
| Client 1 | `backdoor` | 1099 | 14.07% | 26.43% | 99.82% | 99.15% | +0.67 pp | OK |
| Client 1 | `ddos` | 563 | 14.07% | 13.54% | 83.48% | 86.20% | -2.72 pp | OK |
| Client 1 | `dos` | 7 | 14.07% | 0.16% | 100.00% | 91.60% | +8.40 pp | OK |
| Client 1 | `injection` | 17 | 14.07% | 0.42% | 0.00% | 85.15% | -85.15 pp | OK |
| Client 1 | `mitm` | 11 | 14.07% | 0.25% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `normal` | 485 | 14.07% | 11.67% | 90.72% | 97.72% | -7.00 pp | OK |
| Client 1 | `password` | 702 | 14.07% | 16.88% | 87.18% | 86.60% | +0.58 pp | OK |
| Client 1 | `ransomware` | 329 | 14.07% | 7.92% | 91.49% | 96.35% | -4.86 pp | OK |
| Client 1 | `scanning` | 80 | 14.07% | 1.93% | 67.50% | 67.15% | +0.35 pp | OK |
| Client 1 | `xss` | 865 | 14.07% | 20.80% | 95.26% | 92.80% | +2.46 pp | OK |
| Client 2 | `backdoor` | 4 | 13.94% | 0.10% | 25.00% | 99.15% | -74.15 pp | OK |
| Client 2 | `ddos` | 823 | 13.94% | 19.97% | 86.27% | 86.20% | +0.07 pp | OK |
| Client 2 | `dos` | 698 | 13.94% | 16.94% | 97.71% | 91.60% | +6.11 pp | OK |
| Client 2 | `injection` | 314 | 13.94% | 7.62% | 85.67% | 85.15% | +0.52 pp | OK |
| Client 2 | `mitm` | 82 | 13.94% | 1.99% | 51.22% | 0.00% | +51.22 pp | ⚠️ ALERT |
| Client 2 | `normal` | 201 | 13.94% | 4.89% | 94.53% | 97.72% | -3.19 pp | OK |
| Client 2 | `password` | 781 | 13.94% | 18.97% | 90.78% | 86.60% | +4.18 pp | OK |
| Client 2 | `ransomware` | 222 | 13.94% | 5.39% | 92.79% | 96.35% | -3.56 pp | OK |
| Client 2 | `scanning` | 400 | 13.94% | 9.71% | 89.00% | 67.15% | +21.85 pp | OK |
| Client 2 | `xss` | 594 | 13.94% | 14.41% | 83.84% | 92.80% | -8.96 pp | OK |
| Client 3 | `backdoor` | 636 | 19.46% | 11.07% | 99.69% | 99.15% | +0.54 pp | OK |
| Client 3 | `ddos` | 4 | 19.46% | 0.07% | 0.00% | 86.20% | -86.20 pp | OK |
| Client 3 | `dos` | 177 | 19.46% | 3.07% | 87.01% | 91.60% | -4.59 pp | OK |
| Client 3 | `injection` | 903 | 19.46% | 15.70% | 91.58% | 85.15% | +6.43 pp | OK |
| Client 3 | `mitm` | 7 | 19.46% | 0.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `normal` | 3131 | 19.46% | 54.45% | 99.20% | 97.72% | +1.48 pp | OK |
| Client 3 | `password` | 137 | 19.46% | 2.38% | 21.17% | 86.60% | -65.43 pp | OK |
| Client 3 | `ransomware` | 44 | 19.46% | 0.76% | 77.27% | 96.35% | -19.08 pp | OK |
| Client 3 | `scanning` | 2 | 19.46% | 0.04% | 0.00% | 67.15% | -67.15 pp | OK |
| Client 3 | `xss` | 709 | 19.46% | 12.33% | 85.61% | 92.80% | -7.19 pp | OK |
| Client 4 | `backdoor` | 325 | 25.44% | 4.32% | 98.46% | 99.15% | -0.69 pp | OK |
| Client 4 | `ddos` | 1058 | 25.44% | 14.07% | 91.59% | 86.20% | +5.39 pp | OK |
| Client 4 | `dos` | 41 | 25.44% | 0.55% | 87.80% | 91.60% | -3.80 pp | OK |
| Client 4 | `injection` | 9 | 25.44% | 0.12% | 0.00% | 85.15% | -85.15 pp | OK |
| Client 4 | `mitm` | 46 | 25.44% | 0.62% | 54.35% | 0.00% | +54.35 pp | ⚠️ ALERT |
| Client 4 | `normal` | 2147 | 25.44% | 28.56% | 97.07% | 97.72% | -0.65 pp | OK |
| Client 4 | `password` | 81 | 25.44% | 1.07% | 83.95% | 86.60% | -2.65 pp | OK |
| Client 4 | `ransomware` | 1256 | 25.44% | 16.71% | 96.82% | 96.35% | +0.47 pp | OK |
| Client 4 | `scanning` | 2263 | 25.44% | 30.10% | 95.32% | 67.15% | +28.17 pp | OK |
| Client 4 | `xss` | 291 | 25.44% | 3.88% | 69.07% | 92.80% | -23.73 pp | OK |

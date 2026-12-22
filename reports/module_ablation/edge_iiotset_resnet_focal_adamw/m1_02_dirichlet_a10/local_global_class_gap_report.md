# 🔍 Local–Global Class Gap Diagnostic Report: `m1_02_dirichlet_a10`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **16** (Vòng cuối `Round 8`: **2** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `Ransomware` | 21.95% | 4.45% | **58.33%** | 11.08% | **+47.25** |
| 8 | Client 3 | `Ransomware` | 13.72% | 33.32% | **99.80%** | 11.08% | **+88.72** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `Fingerprinting` | 16.07% | 0.52% | 72.73% | 12.00% | +60.73 pp |
| 1 | Client 0 | `Ransomware` | 16.07% | 2.57% | 55.91% | 6.41% | +49.50 pp |
| 1 | Client 1 | `Fingerprinting` | 21.95% | 1.10% | 64.15% | 12.00% | +52.15 pp |
| 1 | Client 3 | `Ransomware` | 13.72% | 33.32% | 95.15% | 6.41% | +88.74 pp |
| 2 | Client 3 | `Ransomware` | 13.72% | 33.32% | 95.15% | 7.33% | +87.82 pp |
| 3 | Client 0 | `Ransomware` | 16.07% | 2.57% | 55.91% | 9.16% | +46.76 pp |
| 3 | Client 1 | `Ransomware` | 21.95% | 4.45% | 84.72% | 9.16% | +75.56 pp |
| 3 | Client 3 | `Ransomware` | 13.72% | 33.32% | 95.15% | 9.16% | +85.99 pp |
| 4 | Client 3 | `Ransomware` | 13.72% | 33.32% | 99.90% | 11.08% | +88.82 pp |
| 5 | Client 1 | `Ransomware` | 21.95% | 4.45% | 85.19% | 11.08% | +74.10 pp |
| 5 | Client 3 | `Ransomware` | 13.72% | 33.32% | 95.15% | 11.08% | +84.07 pp |
| 6 | Client 1 | `Ransomware` | 21.95% | 4.45% | 87.04% | 4.95% | +82.09 pp |
| 6 | Client 3 | `Ransomware` | 13.72% | 33.32% | 99.80% | 4.95% | +94.86 pp |
| 7 | Client 3 | `Ransomware` | 13.72% | 33.32% | 95.25% | 9.62% | +85.63 pp |
| 8 | Client 1 | `Ransomware` | 21.95% | 4.45% | 58.33% | 11.08% | +47.25 pp |
| 8 | Client 3 | `Ransomware` | 13.72% | 33.32% | 99.80% | 11.08% | +88.72 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 83 | 16.07% | 2.07% | 36.14% | 45.59% | -9.44 pp | OK |
| Client 0 | `DDoS_HTTP` | 263 | 16.07% | 7.47% | 74.52% | 83.81% | -9.28 pp | OK |
| Client 0 | `DDoS_TCP` | 691 | 16.07% | 19.56% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 450 | 16.07% | 12.47% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 22 | 16.07% | 0.52% | 72.73% | 71.00% | +1.73 pp | OK |
| Client 0 | `MITM` | 31 | 16.07% | 0.75% | 29.03% | 100.00% | -70.97 pp | OK |
| Client 0 | `Normal` | 3 | 16.07% | 0.07% | 100.00% | 82.96% | +17.04 pp | OK |
| Client 0 | `Password` | 33 | 16.07% | 1.06% | 54.55% | 57.96% | -3.41 pp | OK |
| Client 0 | `Port_Scanning` | 363 | 16.07% | 10.11% | 60.61% | 51.94% | +8.67 pp | OK |
| Client 0 | `Ransomware` | 93 | 16.07% | 2.57% | 9.68% | 11.08% | -1.40 pp | OK |
| Client 0 | `SQL_injection` | 711 | 16.07% | 20.61% | 91.70% | 88.55% | +3.15 pp | OK |
| Client 0 | `Uploading` | 416 | 16.07% | 11.49% | 76.20% | 54.43% | +21.77 pp | OK |
| Client 0 | `Vulnerability_scanner` | 284 | 16.07% | 8.39% | 93.31% | 89.58% | +3.73 pp | OK |
| Client 0 | `XSS` | 108 | 16.07% | 2.85% | 68.52% | 81.99% | -13.47 pp | OK |
| Client 1 | `Backdoor` | 109 | 21.95% | 2.24% | 4.59% | 45.59% | -41.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 293 | 21.95% | 6.05% | 82.94% | 83.81% | -0.87 pp | OK |
| Client 1 | `DDoS_ICMP` | 316 | 21.95% | 6.52% | 97.47% | 99.72% | -2.25 pp | OK |
| Client 1 | `DDoS_TCP` | 43 | 21.95% | 0.88% | 53.49% | 100.00% | -46.51 pp | OK |
| Client 1 | `DDoS_UDP` | 263 | 21.95% | 5.42% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 53 | 21.95% | 1.10% | 81.13% | 71.00% | +10.13 pp | OK |
| Client 1 | `MITM` | 96 | 21.95% | 1.98% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Normal` | 200 | 21.95% | 4.13% | 95.50% | 82.96% | +12.54 pp | OK |
| Client 1 | `Password` | 851 | 21.95% | 17.54% | 86.02% | 57.96% | +28.06 pp | OK |
| Client 1 | `Port_Scanning` | 226 | 21.95% | 4.65% | 54.87% | 51.94% | +2.93 pp | OK |
| Client 1 | `Ransomware` | 216 | 21.95% | 4.45% | 58.33% | 11.08% | +47.25 pp | ⚠️ ALERT |
| Client 1 | `SQL_injection` | 159 | 21.95% | 3.27% | 72.33% | 88.55% | -16.23 pp | OK |
| Client 1 | `Uploading` | 753 | 21.95% | 15.52% | 70.39% | 54.43% | +15.95 pp | OK |
| Client 1 | `Vulnerability_scanner` | 659 | 21.95% | 13.60% | 87.86% | 89.58% | -1.72 pp | OK |
| Client 1 | `XSS` | 613 | 21.95% | 12.64% | 80.10% | 81.99% | -1.89 pp | OK |
| Client 2 | `Backdoor` | 829 | 27.72% | 13.53% | 15.20% | 45.59% | -30.39 pp | OK |
| Client 2 | `DDoS_HTTP` | 374 | 27.72% | 6.10% | 91.71% | 83.81% | +7.90 pp | OK |
| Client 2 | `DDoS_ICMP` | 871 | 27.72% | 14.21% | 100.00% | 99.72% | +0.28 pp | OK |
| Client 2 | `DDoS_TCP` | 402 | 27.72% | 6.57% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `DDoS_UDP` | 639 | 27.72% | 10.44% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 4 | 27.72% | 0.07% | 25.00% | 71.00% | -46.00 pp | OK |
| Client 2 | `MITM` | 16 | 27.72% | 0.25% | 37.50% | 100.00% | -62.50 pp | OK |
| Client 2 | `Normal` | 1966 | 27.72% | 32.11% | 94.81% | 82.96% | +11.85 pp | OK |
| Client 2 | `Password` | 63 | 27.72% | 1.02% | 58.73% | 57.96% | +0.77 pp | OK |
| Client 2 | `Port_Scanning` | 258 | 27.72% | 4.22% | 53.49% | 51.94% | +1.55 pp | OK |
| Client 2 | `Ransomware` | 86 | 27.72% | 1.41% | 0.00% | 11.08% | -11.08 pp | OK |
| Client 2 | `SQL_injection` | 171 | 27.72% | 2.79% | 76.61% | 88.55% | -11.95 pp | OK |
| Client 2 | `Uploading` | 100 | 27.72% | 1.63% | 54.00% | 54.43% | -0.43 pp | OK |
| Client 2 | `Vulnerability_scanner` | 167 | 27.72% | 2.72% | 89.82% | 89.58% | +0.24 pp | OK |
| Client 2 | `XSS` | 179 | 27.72% | 2.92% | 88.83% | 81.99% | +6.84 pp | OK |
| Client 3 | `Backdoor` | 197 | 13.72% | 6.49% | 0.00% | 45.59% | -45.59 pp | OK |
| Client 3 | `DDoS_HTTP` | 13 | 13.72% | 0.44% | 46.15% | 83.81% | -37.65 pp | OK |
| Client 3 | `DDoS_ICMP` | 233 | 13.72% | 7.70% | 99.14% | 99.72% | -0.57 pp | OK |
| Client 3 | `DDoS_TCP` | 198 | 13.72% | 6.53% | 39.39% | 100.00% | -60.61 pp | OK |
| Client 3 | `DDoS_UDP` | 83 | 13.72% | 2.74% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 39 | 13.72% | 1.29% | 64.10% | 71.00% | -6.90 pp | OK |
| Client 3 | `MITM` | 11 | 13.72% | 0.38% | 45.45% | 100.00% | -54.55 pp | OK |
| Client 3 | `Normal` | 161 | 13.72% | 5.32% | 81.37% | 82.96% | -1.60 pp | OK |
| Client 3 | `Password` | 399 | 13.72% | 13.15% | 100.00% | 57.96% | +42.04 pp | OK |
| Client 3 | `Port_Scanning` | 449 | 13.72% | 14.80% | 48.78% | 51.94% | -3.16 pp | OK |
| Client 3 | `Ransomware` | 1010 | 13.72% | 33.32% | 99.80% | 11.08% | +88.72 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 97 | 13.72% | 3.19% | 75.26% | 88.55% | -13.30 pp | OK |
| Client 3 | `Uploading` | 34 | 13.72% | 1.12% | 29.41% | 54.43% | -25.02 pp | OK |
| Client 3 | `Vulnerability_scanner` | 90 | 13.72% | 2.96% | 85.56% | 89.58% | -4.03 pp | OK |
| Client 3 | `XSS` | 17 | 13.72% | 0.57% | 64.71% | 81.99% | -17.28 pp | OK |
| Client 4 | `Backdoor` | 219 | 20.54% | 4.84% | 56.62% | 45.59% | +11.03 pp | OK |
| Client 4 | `DDoS_HTTP` | 533 | 20.54% | 11.75% | 90.24% | 83.81% | +6.44 pp | OK |
| Client 4 | `DDoS_ICMP` | 553 | 20.54% | 12.18% | 100.00% | 99.72% | +0.28 pp | OK |
| Client 4 | `DDoS_TCP` | 97 | 20.54% | 2.13% | 47.42% | 100.00% | -52.58 pp | OK |
| Client 4 | `DDoS_UDP` | 602 | 20.54% | 13.26% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 25 | 20.54% | 0.55% | 20.00% | 71.00% | -51.00 pp | OK |
| Client 4 | `MITM` | 20 | 20.54% | 0.45% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Normal` | 1072 | 20.54% | 23.62% | 94.31% | 82.96% | +11.35 pp | OK |
| Client 4 | `Password` | 48 | 20.54% | 1.07% | 47.92% | 57.96% | -10.04 pp | OK |
| Client 4 | `Port_Scanning` | 119 | 20.54% | 2.61% | 44.54% | 51.94% | -7.40 pp | OK |
| Client 4 | `Ransomware` | 127 | 20.54% | 2.79% | 1.57% | 11.08% | -9.51 pp | OK |
| Client 4 | `SQL_injection` | 286 | 20.54% | 6.29% | 76.57% | 88.55% | -11.98 pp | OK |
| Client 4 | `Uploading` | 143 | 20.54% | 3.16% | 50.35% | 54.43% | -4.08 pp | OK |
| Client 4 | `Vulnerability_scanner` | 197 | 20.54% | 4.34% | 88.32% | 89.58% | -1.26 pp | OK |
| Client 4 | `XSS` | 497 | 20.54% | 10.95% | 88.73% | 81.99% | +6.74 pp | OK |

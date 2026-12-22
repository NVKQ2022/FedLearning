# 🔍 Local–Global Class Gap Diagnostic Report: `m4_03_partial_participation_06`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **15** (Vòng cuối `Round 8`: **3** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | **89.11%** | 0.00% | **+89.11** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **99.86%** | 0.00% | **+99.86** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **99.38%** | 8.92% | **+90.46** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 9.27% | +90.73 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 17.36% | +72.12 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 0.00% | +50.99 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.27% | 0.09% | +89.17 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.03% | 0.00% | +97.03 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 11.62% | +45.97 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 4 | Client 2 | `Ransomware` | 19.34% | 11.82% | 60.79% | 10.35% | +50.44 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 10.35% | +89.24 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 4.80% | +91.74 pp |
| 7 | Client 0 | `Ransomware` | 17.76% | 3.84% | 54.30% | 0.00% | +54.30 pp |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | 89.11% | 0.00% | +89.11 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 0.00% | +99.86 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 99.38% | 8.92% | +90.46 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 8.92% | -8.92 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 87.43% | 46.31% | +41.13 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.96% | 99.79% | -1.83 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 41.85% | +6.50 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 80.77% | 81.00% | -0.23 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 93.97% | 99.79% | -5.82 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 50.79% | 59.06% | -8.27 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 50.00% | 44.29% | +5.71 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 89.11% | 0.00% | +89.11 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 83.26% | 99.13% | -15.87 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 50.54% | -5.08 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 88.89% | -25.73 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 84.65% | 81.99% | +2.66 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 8.92% | -8.92 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 41.76% | 46.31% | -4.55 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 41.85% | -2.74 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 81.00% | -51.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 25.62% | -25.62 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 99.79% | -17.49 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 64.71% | 59.06% | +5.65 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.29% | -44.29 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 0.00% | +99.86 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 96.96% | 99.13% | -2.16 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 50.54% | +16.13 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.68% | 88.89% | +5.79 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 53.33% | 81.99% | -28.66 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 99.38% | 8.92% | +90.46 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 18.75% | 46.31% | -27.56 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 99.17% | 99.79% | -0.61 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 73.91% | 81.00% | -7.09 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 32.54% | 25.62% | +6.92 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 99.79% | -16.63 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 90.11% | 59.06% | +31.05 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.29% | -4.29 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 72.95% | 99.13% | -26.18 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 58.89% | 50.54% | +8.35 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 86.11% | 88.89% | -2.78 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 82.33% | 81.99% | +0.34 pp | OK |

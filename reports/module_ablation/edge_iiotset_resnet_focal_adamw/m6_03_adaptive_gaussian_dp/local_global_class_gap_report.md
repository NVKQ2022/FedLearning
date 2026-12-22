# 🔍 Local–Global Class Gap Diagnostic Report: `m6_03_adaptive_gaussian_dp`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **74** (Vòng cuối `Round 8`: **5** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | **100.00%** | 17.36% | **+82.64** |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | **82.19%** | 14.00% | **+68.19** |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | **73.08%** | 14.00% | **+59.08** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.81%** | 0.00% | **+96.81** |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | **99.21%** | 17.36% | **+81.85** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 97.37% | 0.00% | +97.37 pp |
| 1 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 4.49% | +75.73 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 0.00% | +50.99 pp |
| 1 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 54.75% | 1.36% | +53.40 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 93.43% | 0.00% | +93.43 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 62.37% | 0.00% | +62.37 pp |
| 1 | Client 1 | `DDoS_UDP` | 21.87% | 0.94% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 12.00% | +72.93 pp |
| 1 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 4.49% | +89.93 pp |
| 1 | Client 1 | `Password` | 21.87% | 6.24% | 63.91% | 0.00% | +63.91 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Normal` | 19.34% | 34.17% | 94.18% | 4.49% | +89.69 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 60.40% | 0.00% | +60.40 pp |
| 1 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 73.85% | 1.36% | +72.50 pp |
| 1 | Client 2 | `XSS` | 19.34% | 4.74% | 66.34% | 0.00% | +66.34 pp |
| 1 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Normal` | 18.14% | 11.27% | 82.30% | 4.49% | +77.82 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 0.00% | +97.40 pp |
| 1 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 100.00% | 1.36% | +98.64 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 1 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 1 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 4.49% | +78.68 pp |
| 1 | Client 4 | `Password` | 22.89% | 15.81% | 62.70% | 0.00% | +62.70 pp |
| 1 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 55.56% | 1.36% | +54.20 pp |
| 1 | Client 4 | `Uploading` | 22.89% | 7.11% | 71.67% | 0.00% | +71.67 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 72.48% | 0.00% | +72.48 pp |
| 2 | Client 0 | `Uploading` | 17.76% | 24.02% | 92.79% | 0.00% | +92.79 pp |
| 2 | Client 0 | `XSS` | 17.76% | 7.52% | 58.64% | 1.19% | +57.45 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 18.00% | +66.93 pp |
| 2 | Client 1 | `Password` | 21.87% | 6.24% | 54.30% | 0.00% | +54.30 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 18.87% | +38.72 pp |
| 2 | Client 2 | `XSS` | 19.34% | 4.74% | 54.46% | 1.19% | +53.26 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 2 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 18.00% | +60.26 pp |
| 2 | Client 4 | `Password` | 22.89% | 15.81% | 79.22% | 0.00% | +79.22 pp |
| 2 | Client 4 | `Uploading` | 22.89% | 7.11% | 56.11% | 0.00% | +56.11 pp |
| 2 | Client 4 | `XSS` | 22.89% | 16.67% | 80.66% | 1.19% | +79.47 pp |
| 3 | Client 0 | `Uploading` | 17.76% | 24.02% | 90.99% | 2.73% | +88.26 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 80.82% | 18.00% | +62.82 pp |
| 3 | Client 1 | `Password` | 21.87% | 6.24% | 67.55% | 10.41% | +57.14 pp |
| 3 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 18.00% | +55.08 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 3 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 18.00% | +42.87 pp |
| 3 | Client 4 | `Password` | 22.89% | 15.81% | 90.49% | 10.41% | +80.08 pp |
| 3 | Client 4 | `Uploading` | 22.89% | 7.11% | 53.89% | 2.73% | +51.16 pp |
| 4 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 17.00% | +67.93 pp |
| 4 | Client 1 | `Password` | 21.87% | 6.24% | 55.63% | 19.32% | +36.31 pp |
| 4 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 17.00% | +56.08 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 4 | Client 4 | `Password` | 22.89% | 15.81% | 80.73% | 19.32% | +61.41 pp |
| 5 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 18.00% | +66.93 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 5 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 18.00% | +64.61 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 6 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 15.00% | +64.45 pp |
| 6 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 50.00% | 15.00% | +35.00 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 6 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 15.00% | +63.26 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 7 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 7 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 83.56% | 14.00% | +69.56 pp |
| 7 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 80.77% | 14.00% | +66.77 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 14.00% | +68.19 pp |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 14.00% | +59.08 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 32.67% | -32.67 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 91.51% | +8.49 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 14.00% | -14.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp | ⚠️ ALERT |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 82.96% | -2.74 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 40.30% | 37.24% | +3.06 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.98% | 57.23% | -4.25 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 69.51% | 83.41% | -13.91 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 88.76% | 41.77% | +46.99 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 88.76% | 87.00% | +1.76 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 66.10% | 69.05% | -2.95 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 91.27% | 32.67% | +58.60 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 100.00% | -2.34 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 91.51% | -49.71 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 14.00% | +68.19 pp | ⚠️ ALERT |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 17.36% | -17.36 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 82.96% | +11.45 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 80.46% | 37.24% | +43.23 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 6.25% | 57.23% | -50.98 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 44.12% | 83.41% | -39.30 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 42.67% | 41.77% | +0.89 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 87.26% | 87.00% | +0.25 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 39.22% | 69.05% | -29.84 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.93% | 32.67% | +60.26 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 98.64% | 100.00% | -1.36 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 91.51% | -43.16 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 14.00% | +59.08 pp | ⚠️ ALERT |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 94.18% | 82.96% | +11.22 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 25.40% | 37.24% | -11.84 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 64.16% | 57.23% | +6.92 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 84.17% | 83.41% | +0.76 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 41.77% | +3.68 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.00% | -23.85 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 55.45% | 69.05% | -13.61 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 36.26% | 32.67% | +3.59 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 91.51% | -52.40 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 23.53% | 14.00% | +9.53 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 17.36% | -17.36 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 82.96% | -0.66 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 23.53% | 37.24% | -13.71 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.73% | 57.23% | +42.49 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 97.90% | 83.41% | +14.48 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 0.00% | 41.77% | -41.77 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.09% | 87.00% | +6.09 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 13.33% | 69.05% | -55.72 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 12.50% | 32.67% | -20.17 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 13.04% | 14.00% | -0.96 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 82.96% | +0.20 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 67.71% | 37.24% | +30.47 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 59.90% | 83.41% | -23.51 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 66.39% | 41.77% | +24.62 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 83.89% | 87.00% | -3.12 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 88.49% | 69.05% | +19.44 pp | OK |

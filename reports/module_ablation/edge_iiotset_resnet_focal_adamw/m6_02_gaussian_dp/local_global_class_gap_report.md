# 🔍 Local–Global Class Gap Diagnostic Report: `m6_02_gaussian_dp`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **79** (Vòng cuối `Round 8`: **6** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | **52.98%** | 15.11% | **+37.87** |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **57.59%** | 7.75% | **+49.85** |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | **57.69%** | 7.75% | **+49.95** |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | **99.80%** | 15.11% | **+84.69** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **91.37%** | 15.11% | **+76.26** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.11%** | 0.29% | **+95.81** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 0.00% | +92.11 pp |
| 1 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 73.77% | 0.00% | +73.77 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 54.92% | 12.54% | +42.38 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 86.16% | 0.00% | +86.16 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 0.00% | +84.93 pp |
| 1 | Client 1 | `Password` | 21.87% | 6.24% | 85.43% | 18.12% | +67.31 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 88.22% | 0.00% | +88.22 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 0.00% | +73.08 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.23% | 4.76% | +92.47 pp |
| 1 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 82.34% | 0.00% | +82.34 pp |
| 1 | Client 2 | `XSS` | 19.34% | 4.74% | 53.96% | 12.54% | +41.42 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 4.76% | +92.64 pp |
| 1 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 1 | Client 4 | `Password` | 22.89% | 15.81% | 80.60% | 18.12% | +62.48 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 81.97% | 12.54% | +69.43 pp |
| 2 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 9.07% | +90.93 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 0.00% | +92.11 pp |
| 2 | Client 0 | `XSS` | 17.76% | 7.52% | 51.53% | 11.44% | +40.08 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 95.39% | 7.20% | +88.19 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 12.00% | +72.93 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 88.74% | 7.20% | +81.55 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.82% | 14.19% | +83.63 pp |
| 2 | Client 2 | `XSS` | 19.34% | 4.74% | 51.49% | 11.44% | +40.04 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 14.19% | +83.20 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 2 | Client 4 | `XSS` | 22.89% | 16.67% | 83.99% | 11.44% | +72.54 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 11.17% | +41.81 pp |
| 3 | Client 0 | `XSS` | 17.76% | 7.52% | 64.07% | 12.54% | +51.53 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 88.14% | 16.29% | +71.85 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 13.00% | +69.19 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 85.34% | 16.29% | +69.05 pp |
| 3 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 13.00% | +60.08 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 53.85% | 0.00% | +53.85 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 98.61% | 11.17% | +87.44 pp |
| 3 | Client 2 | `XSS` | 19.34% | 4.74% | 57.92% | 12.54% | +45.38 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 98.36% | 11.17% | +87.18 pp |
| 3 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 13.00% | +69.61 pp |
| 3 | Client 4 | `XSS` | 22.89% | 16.67% | 72.95% | 12.54% | +60.42 pp |
| 4 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.32% | 14.65% | +37.67 pp |
| 4 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 83.56% | 12.00% | +71.56 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 4 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 4 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 4 | Client 2 | `Ransomware` | 19.34% | 11.82% | 99.80% | 14.65% | +85.15 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 14.65% | +85.21 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 3.63% | +93.19 pp |
| 4 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 12.00% | +48.87 pp |
| 5 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 12.73% | +40.25 pp |
| 5 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 5 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 5 | Client 2 | `Ransomware` | 19.34% | 11.82% | 64.75% | 12.73% | +52.02 pp |
| 5 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 12.73% | +86.86 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.98% | +95.92 pp |
| 6 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 13.64% | +39.34 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.20% | +99.80 pp |
| 6 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.20% | +57.49 pp |
| 6 | Client 2 | `Ransomware` | 19.34% | 11.82% | 99.41% | 13.64% | +85.76 pp |
| 6 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.81% | 13.64% | +84.16 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.46% | 0.88% | +95.58 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 2.58% | +97.42 pp |
| 7 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 2.58% | +55.11 pp |
| 7 | Client 2 | `Ransomware` | 19.34% | 11.82% | 99.41% | 13.92% | +85.49 pp |
| 7 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.73% | 13.92% | +85.81 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.46% | 0.78% | +95.68 pp |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 15.11% | +37.87 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 7.75% | +49.85 pp |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 7.75% | +49.95 pp |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | 99.80% | 15.11% | +84.69 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 91.37% | 15.11% | +76.26 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.11% | 0.29% | +95.81 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.29% | -0.29 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 42.42% | -42.42 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 59.00% | -59.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 90.91% | +9.09 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 33.33% | 51.05% | -17.72 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 7.75% | -7.75 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.98% | 15.11% | +37.87 pp | ⚠️ ALERT |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 73.11% | 65.96% | +7.16 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 93.64% | 65.73% | +27.91 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 89.53% | 88.59% | +0.94 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 61.36% | 67.66% | -6.31 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.29% | -0.29 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 92.26% | 42.42% | +49.83 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 96.49% | 99.65% | -3.15 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 59.00% | +23.19 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 90.91% | -90.91 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 94.77% | -0.36 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 78.15% | 51.05% | +27.09 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 57.59% | 7.75% | +49.85 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 8.33% | 15.11% | -6.78 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 57.35% | 65.96% | -8.60 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 50.67% | 65.73% | -15.06 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 86.87% | 88.59% | -1.72 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 43.14% | 67.66% | -24.52 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.29% | -0.29 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 84.56% | 42.42% | +42.13 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 47.25% | 100.00% | -52.75 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 26.92% | 59.00% | -32.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 25.40% | 51.05% | -25.65 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 7.75% | +49.95 pp | ⚠️ ALERT |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 99.80% | 15.11% | +84.69 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 89.68% | 65.96% | +23.72 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 50.91% | 65.73% | -14.82 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 88.59% | -25.43 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 58.91% | 67.66% | -8.75 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.29% | -0.29 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 25.27% | 42.42% | -17.15 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 38.12% | 100.00% | -61.88 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 11.76% | 59.00% | -47.24 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 90.91% | -90.91 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 93.58% | 94.77% | -1.19 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 23.53% | 51.05% | -27.52 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 7.75% | -7.75 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 91.37% | 15.11% | +76.26 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 99.53% | 65.96% | +33.58 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 33.33% | 65.73% | -32.39 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 92.95% | 88.59% | +4.36 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 6.67% | 67.66% | -60.99 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.11% | 0.29% | +95.81 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 25.00% | 42.42% | -17.42 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 99.17% | 99.65% | -0.47 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 60.87% | 59.00% | +1.87 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 90.91% | +8.30 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 89.61% | 51.05% | +38.56 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 7.75% | +32.25 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 70.05% | 65.96% | +4.09 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 46.67% | 65.73% | -19.06 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 80.56% | 88.59% | -8.04 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 81.85% | 67.66% | +14.19 pp | OK |

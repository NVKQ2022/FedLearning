# 🔍 Local–Global Class Gap Diagnostic Report: `07a_mod3_comm_noop_05mbps`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **24** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.55%** | 0.00% | **+96.55** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 14.88% | +77.23 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 20.00% | +59.45 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 20.00% | +53.08 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.82% | 18.77% | +79.05 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 18.77% | +78.62 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.88% | +84.33 pp |
| 2 | Client 0 | `Ransomware` | 17.76% | 3.84% | 60.26% | 15.20% | +45.06 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 64.55% | 15.20% | +49.35 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.67% | 15.20% | +82.47 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 3.04% | +93.86 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 19.01% | +73.06 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 53.64% | 10.16% | +43.48 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 10.16% | +89.84 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 10.16% | +89.42 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.28% | 3.53% | +92.75 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 5 | Client 0 | `Ransomware` | 17.76% | 3.84% | 54.30% | 16.67% | +37.64 pp |
| 5 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 16.67% | +83.33 pp |
| 5 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 16.67% | +83.20 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 0.00% | +96.99 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 0.00% | +96.99 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.00% | +97.17 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 51.70% | -51.70 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 27.00% | -27.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 60.70% | 69.17% | -8.47 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 53.64% | 22.99% | +30.66 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 77.70% | 98.16% | -20.45 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 95.02% | 62.61% | +32.41 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 90.70% | 89.98% | +0.72 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 62.71% | 82.19% | -19.48 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 95.22% | 51.70% | +43.52 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 98.83% | 100.00% | -1.17 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 83.56% | 27.00% | +56.56 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.63% | 94.77% | -0.14 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 82.12% | 69.17% | +12.95 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 9.03% | 22.99% | -13.96 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 48.53% | 98.16% | -49.63 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 61.33% | 62.61% | -1.28 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 85.33% | 89.98% | -4.65 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 82.19% | -31.21 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.93% | 51.70% | +41.23 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 50.00% | 27.00% | +23.00 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 93.01% | 94.77% | -1.76 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 50.79% | 69.17% | -18.38 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 100.00% | 22.99% | +77.01 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 83.95% | 98.16% | -14.21 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 47.27% | 62.61% | -15.34 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 89.98% | -26.82 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 57.43% | 82.19% | -24.76 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 43.96% | 51.70% | -7.75 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 27.00% | +2.41 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 52.94% | 69.17% | -16.23 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.59% | 22.99% | +76.60 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 98.13% | 98.16% | -0.03 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 62.61% | +4.06 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.68% | 89.98% | +4.70 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 82.19% | -48.86 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 50.00% | 51.70% | -1.70 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 65.22% | 27.00% | +38.22 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 96.12% | 69.17% | +26.95 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 71.50% | 98.16% | -26.66 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 55.56% | 62.61% | -7.05 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 86.11% | 89.98% | -3.87 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 82.44% | 82.19% | +0.25 pp | OK |

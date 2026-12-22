# 🔍 Local–Global Class Gap Diagnostic Report: `m2_02_heterogeneous_5tier`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **20** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.81%** | 0.00% | **+96.81** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 9.09% | +80.38 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.33% | 17.58% | +32.75 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 94.59% | 17.14% | +77.45 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.28% | 17.52% | +72.76 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.66% | 17.52% | +72.14 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 76.63% | 17.58% | +59.05 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.12% | 17.58% | +79.54 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 9.09% | +82.97 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 17.36% | +74.71 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.83% | +80.17 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 99.03% | 0.00% | +99.03 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.28% | 0.00% | +96.28 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.00% | +96.73 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 50.57% | -50.57 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 69.00% | -69.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 58.21% | 60.86% | -2.65 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 23.90% | +30.40 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 82.95% | 98.16% | -15.21 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 81.44% | 49.56% | +31.88 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 87.98% | 89.68% | -1.70 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 74.58% | 81.99% | -7.41 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 94.56% | 50.57% | +44.00 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 96.49% | 99.79% | -3.30 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 79.45% | 69.00% | +10.45 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 85.76% | 60.86% | +24.90 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 57.59% | 44.39% | +13.20 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 11.11% | 23.90% | -12.79 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 41.18% | 98.16% | -56.98 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 54.67% | 49.56% | +5.10 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 90.35% | 89.68% | +0.66 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 81.99% | -31.01 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 90.71% | 50.57% | +40.14 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 99.32% | 99.79% | -0.47 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 69.23% | 69.00% | +0.23 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 52.38% | 60.86% | -8.48 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 100.00% | 23.90% | +76.10 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 81.65% | 98.16% | -16.51 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 49.56% | -4.11 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 89.68% | -26.52 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 78.71% | 81.99% | -3.28 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 83.52% | 50.57% | +32.95 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 69.00% | -39.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 52.94% | 60.86% | -7.92 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 23.90% | +75.96 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 85.98% | 98.16% | -12.18 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 49.56% | +17.10 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.38% | 89.68% | +3.70 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 81.99% | -48.66 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 37.50% | 50.57% | -13.07 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 99.79% | -2.27 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 69.00% | +9.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 64.08% | 60.86% | +3.22 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 75.85% | 98.16% | -22.31 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 61.39% | 49.56% | +11.83 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 85.56% | 89.68% | -4.13 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 96.92% | 81.99% | +14.93 pp | OK |

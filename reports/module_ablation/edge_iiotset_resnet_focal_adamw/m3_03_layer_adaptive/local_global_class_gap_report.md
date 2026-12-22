# 🔍 Local–Global Class Gap Diagnostic Report: `m3_03_layer_adaptive`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **15** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.81%** | 3.82% | **+92.99** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 2.06% | +94.84 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 14.88% | +77.19 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 2.45% | +94.36 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.83% | +80.17 pp |
| 3 | Client 2 | `Backdoor` | 19.34% | 5.19% | 50.90% | 0.20% | +50.70 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.20% | +96.53 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 95.24% | 19.83% | +75.40 pp |
| 4 | Client 0 | `MITM` | 17.76% | 0.98% | 97.37% | 19.83% | +77.53 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.37% | 0.00% | +96.37 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 1.18% | +95.55 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.69% | +96.22 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.11% | 0.00% | +96.11 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 3.82% | +92.99 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 4.55% | 3.82% | +0.72 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 100.00% | 47.35% | +52.65 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 41.85% | +58.15 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 74.00% | -74.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 64.68% | 69.37% | -4.69 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 53.64% | 61.17% | -7.53 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 81.31% | 97.28% | -15.97 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 90.77% | 67.96% | +22.81 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 92.25% | 89.78% | +2.47 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 65.08% | 78.81% | -13.72 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 3.82% | -3.82 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 92.75% | 47.35% | +45.40 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 99.65% | -1.98 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 41.85% | -0.05 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 84.93% | 74.00% | +10.93 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 87.09% | 69.37% | +17.72 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 9.72% | 61.17% | -51.45 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 64.71% | 97.28% | -32.58 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 52.00% | 67.96% | -15.96 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 91.12% | 89.78% | +1.34 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 58.82% | 78.81% | -19.98 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.90% | 3.82% | -2.92 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.02% | 47.35% | +44.67 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 96.60% | 99.65% | -3.05 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 41.85% | +6.50 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 80.77% | 74.00% | +6.77 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 46.03% | 69.37% | -23.34 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 98.61% | 61.17% | +37.44 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 88.76% | 97.28% | -8.52 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 67.96% | -22.51 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 89.78% | -26.62 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 57.43% | 78.81% | -21.38 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 3.82% | -3.82 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 35.16% | 47.35% | -12.18 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 41.85% | -2.74 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 74.00% | -44.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 50.00% | 69.37% | -19.37 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 61.17% | +38.69 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 100.00% | 97.28% | +2.72 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 67.96% | -1.30 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 95.11% | 89.78% | +5.33 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 40.00% | 78.81% | -38.81 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.81% | 3.82% | +92.99 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 43.75% | 47.35% | -3.60 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 98.35% | 99.65% | -1.30 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 74.00% | +4.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 92.99% | 69.37% | +23.62 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 71.50% | 97.28% | -25.79 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 64.72% | 67.96% | -3.24 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 86.11% | 89.78% | -3.67 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 76.75% | 78.81% | -2.06 pp | OK |

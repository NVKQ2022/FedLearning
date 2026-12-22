# 🔍 Local–Global Class Gap Diagnostic Report: `m3_01_noop_fp32`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **17** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.08%** | 2.45% | **+94.63** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 15.70% | +73.77 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.62% | 15.44% | +74.19 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 17.00% | +62.45 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 90.84% | 15.44% | +75.40 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 17.00% | +43.87 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 15.70% | +83.50 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.01% | +80.99 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.00% | +97.17 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.01% | +80.20 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 0.00% | +96.99 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 0.00% | +97.08 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.46% | 0.00% | +96.46 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 0.00% | +97.26 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 2.45% | +94.63 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 2.45% | -2.45 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 50.28% | -50.28 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 70.00% | -70.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 56.22% | 64.86% | -8.65 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.32% | 23.17% | +29.15 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 73.11% | 97.87% | -24.75 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 95.12% | 52.09% | +43.03 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 87.98% | 88.19% | -0.21 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 67.12% | 81.99% | -14.87 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 2.45% | -2.45 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 91.93% | 50.28% | +41.64 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 96.49% | 99.79% | -3.30 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 83.56% | 70.00% | +13.56 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 90.07% | 64.86% | +25.20 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 9.72% | 23.17% | -13.45 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 60.29% | 97.87% | -37.57 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 52.00% | 52.09% | -0.09 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 89.96% | 88.19% | +1.77 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 58.82% | 81.99% | -23.17 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 2.45% | -2.45 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 90.58% | 50.28% | +40.29 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 99.32% | 99.79% | -0.47 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 65.38% | 70.00% | -4.62 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 93.97% | 94.77% | -0.80 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 52.38% | 64.86% | -12.48 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 76.63% | 23.17% | +53.47 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 82.34% | 97.87% | -15.53 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 52.09% | -6.64 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 88.19% | -25.04 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 78.71% | 81.99% | -3.28 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 2.45% | -2.45 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 51.65% | 50.28% | +1.36 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 99.77% | 99.79% | -0.02 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 58.82% | 70.00% | -11.18 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 50.00% | 64.86% | -14.86 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 23.17% | +76.69 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 97.66% | 97.87% | -0.20 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 52.09% | +14.57 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.67% | 88.19% | +5.47 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 46.67% | 81.99% | -35.32 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.08% | 2.45% | +94.63 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 37.50% | 50.28% | -12.78 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 99.79% | -2.27 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 70.00% | +8.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 91.36% | 64.86% | +26.50 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 78.26% | 97.87% | -19.61 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 66.94% | 52.09% | +14.85 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 83.89% | 88.19% | -4.31 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 77.70% | 81.99% | -4.29 pp | OK |

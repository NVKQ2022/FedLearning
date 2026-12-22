# 🔍 Local–Global Class Gap Diagnostic Report: `m3_02_fp16`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **18** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.26%** | 2.55% | **+94.71** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 11.57% | +77.90 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 20.00% | +62.19 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 20.00% | +40.87 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 11.57% | +87.64 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 19.83% | +72.27 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 0.00% | +97.26 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 17.31% | +34.35 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 73.07% | 17.31% | +55.76 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.73% | 17.31% | +82.42 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 0.10% | +96.98 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 0.00% | +97.08 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 1.67% | +95.50 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 0.49% | +96.77 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 2.16% | +94.92 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 2.55% | +94.71 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 2.55% | -2.55 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 100.00% | 48.30% | +51.70 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 67.00% | -67.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 61.69% | 85.09% | -23.39 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 50.00% | 44.39% | +5.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 25.27% | +29.03 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 70.16% | 83.22% | -13.06 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 94.59% | 59.79% | +34.81 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 88.76% | 90.38% | -1.62 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 62.37% | 76.82% | -14.44 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 2.55% | -2.55 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 91.93% | 48.30% | +43.63 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 96.49% | 99.86% | -3.37 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 67.00% | +15.19 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 89.40% | 85.09% | +4.32 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 11.81% | 25.27% | -13.47 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 64.71% | 83.22% | -18.51 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 54.67% | 59.79% | -5.12 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 86.87% | 90.38% | -3.50 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 54.90% | 76.82% | -21.91 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.90% | 2.55% | -1.65 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.02% | 48.30% | +43.72 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.96% | 99.86% | -1.90 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 67.00% | +6.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 99.86% | 94.77% | +5.09 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 52.38% | 85.09% | -32.70 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 71.68% | 25.27% | +46.41 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 82.34% | 83.22% | -0.88 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 47.27% | 59.79% | -12.51 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 90.38% | -27.22 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 63.37% | 76.82% | -13.45 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 2.55% | -2.55 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 56.04% | 48.30% | +7.75 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 67.00% | -37.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 55.88% | 85.09% | -29.20 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 25.27% | +74.59 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 95.79% | 83.22% | +12.57 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 59.79% | +6.88 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.68% | 90.38% | +4.30 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 46.67% | 76.82% | -30.15 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.26% | 2.55% | +94.71 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 31.25% | 48.30% | -17.05 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 98.35% | 99.86% | -1.51 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 73.91% | 67.00% | +6.91 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 96.50% | 85.09% | +11.41 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 72.46% | 83.22% | -10.76 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 47.78% | 59.79% | -12.01 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 83.89% | 90.38% | -6.49 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 77.11% | 76.82% | +0.29 pp | OK |

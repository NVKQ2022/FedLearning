# 🔍 Local–Global Class Gap Diagnostic Report: `m4_02_deadline_drop_10s`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **30** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.90%** | 0.00% | **+96.90** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 4.13% | +85.34 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 94.59% | 18.31% | +76.29 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 61.02% | 14.83% | +46.19 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 2 | `XSS` | 19.34% | 4.74% | 53.96% | 14.83% | +39.13 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 4.13% | +95.07 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 75.56% | 14.83% | +60.74 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 4.13% | +85.34 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 10.82% | +89.18 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 50.00% | 10.82% | +39.18 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 4.13% | +95.07 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 14.88% | +77.23 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.88% | +84.33 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.37% | 0.00% | +96.37 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 15.70% | +83.50 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 15.70% | +84.30 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 15.70% | +83.50 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 15.70% | +84.30 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.00% | +96.73 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 15.70% | +83.50 pp |
| 7 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 15.70% | +84.30 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 100.00% | 15.70% | +84.30 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 56.82% | -56.82 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 25.00% | -25.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 21.49% | +78.51 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 63.18% | 59.96% | +3.22 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.98% | 32.05% | +20.93 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 71.15% | 96.61% | -25.46 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 96.18% | 48.69% | +47.50 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 91.09% | 87.80% | +3.29 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 61.69% | 81.39% | -19.70 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 94.73% | 56.82% | +37.91 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 98.83% | 100.00% | -1.17 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 83.56% | 25.00% | +58.56 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 21.49% | -21.49 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 87.42% | 59.96% | +27.46 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 57.59% | 44.39% | +13.20 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 7.64% | 32.05% | -24.41 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 58.82% | 96.61% | -37.78 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 54.67% | 48.69% | +5.98 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 89.19% | 87.80% | +1.39 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 81.39% | -30.41 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 88.48% | 56.82% | +31.66 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 99.32% | 100.00% | -0.68 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 25.00% | +48.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 94.04% | 94.77% | -0.73 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 50.79% | 59.96% | -9.17 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 77.82% | 32.05% | +45.77 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 85.78% | 96.61% | -10.83 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 48.69% | -3.23 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.80% | -24.64 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 78.22% | 81.39% | -3.18 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 82.42% | 56.82% | +25.60 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 25.00% | +4.41 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 21.49% | -21.49 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 52.94% | 59.96% | -7.02 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 32.05% | +67.81 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 82.94% | 96.61% | -13.66 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 48.69% | +17.98 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.68% | 87.80% | +6.88 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 81.39% | -48.06 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 37.50% | 56.82% | -19.32 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 69.57% | 25.00% | +44.57 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 21.49% | +77.72 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 94.99% | 59.96% | +35.03 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 58.45% | 96.61% | -38.15 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 46.39% | 48.69% | -2.30 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 83.33% | 87.80% | -4.46 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 78.77% | 81.39% | -2.63 pp | OK |

# 🔍 Local–Global Class Gap Diagnostic Report: `08_mod3_comm_layer_adaptive`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **18** (Vòng cuối `Round 8`: **4** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | **54.30%** | 15.38% | **+38.92** |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | **69.11%** | 15.38% | **+53.72** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **99.86%** | 15.38% | **+84.48** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.35%** | 5.49% | **+91.85** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 2 | `Backdoor` | 19.34% | 5.19% | 52.70% | 0.59% | +52.11 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 57.82% | 10.81% | +47.02 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 96.58% | 10.81% | +85.77 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.59% | +96.58 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 61.19% | 16.67% | +44.52 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 16.67% | +83.20 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.10% | +96.80 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 19.83% | +69.64 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.59% | +96.23 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.49% | +96.06 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.39% | +96.51 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.28% | 1.08% | +95.20 pp |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | 54.30% | 15.38% | +38.92 pp |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | 69.11% | 15.38% | +53.72 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 15.38% | +84.48 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.35% | 5.49% | +91.85 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 5.49% | -5.49 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 100.00% | 52.37% | +47.63 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 71.00% | -71.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 66.67% | 76.78% | -10.11 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 15.38% | +38.92 pp | ⚠️ ALERT |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 72.46% | 87.68% | -15.22 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 95.65% | 63.29% | +32.36 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 89.53% | 89.19% | +0.35 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 65.76% | 81.99% | -16.23 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 5.49% | -5.49 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 94.56% | 52.37% | +42.20 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 98.83% | 99.79% | -0.96 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 84.93% | 71.00% | +13.93 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 81.82% | 94.77% | -12.96 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 88.41% | 76.78% | +11.63 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 45.14% | 15.38% | +29.75 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 55.88% | 87.68% | -31.80 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 64.00% | 63.29% | +0.71 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 91.51% | 89.19% | +2.32 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 81.99% | -31.01 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 1.35% | 5.49% | -4.14 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 90.71% | 52.37% | +38.34 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.28% | 99.79% | -2.51 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 76.92% | 71.00% | +5.92 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 94.11% | 94.77% | -0.66 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 53.97% | 76.78% | -22.81 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 69.11% | 15.38% | +53.72 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 85.55% | 87.68% | -2.13 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 63.29% | -17.84 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 89.19% | -26.03 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 77.72% | 81.99% | -4.27 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 5.49% | -5.49 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 58.24% | 52.37% | +5.87 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 71.00% | -41.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 52.94% | 76.78% | -23.84 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 15.38% | +84.48 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 95.33% | 87.68% | +7.65 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 63.29% | +3.38 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.53% | 89.19% | +4.34 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 53.33% | 81.99% | -28.66 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.35% | 5.49% | +91.85 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 37.50% | 52.37% | -14.87 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 99.79% | -2.27 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 71.00% | +7.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 73.22% | 76.78% | -3.56 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 70.05% | 87.68% | -17.63 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 67.50% | 63.29% | +4.21 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 80.56% | 89.19% | -8.63 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 95.73% | 81.99% | +13.74 pp | OK |

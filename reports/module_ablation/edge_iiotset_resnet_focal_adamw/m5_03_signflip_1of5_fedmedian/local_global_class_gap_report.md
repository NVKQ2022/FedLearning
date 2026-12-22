# 🔍 Local–Global Class Gap Diagnostic Report: `m5_03_signflip_1of5_fedmedian`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **34** (Vòng cuối `Round 8`: **3** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **100.00%** | 15.89% | **+84.11** |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | **57.69%** | 15.89% | **+41.80** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **95.66%** | 1.18% | **+94.49** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 86.99% | 0.00% | +86.99 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 90.44% | 0.00% | +90.44 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 97.62% | 9.09% | +88.53 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 88.47% | 14.96% | +73.51 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 87.96% | 14.96% | +73.00 pp |
| 2 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 50.00% | 12.00% | +38.00 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 2 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 65.22% | 12.00% | +53.22 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 94.74% | 19.83% | +74.90 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 4 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 1.27% | +95.45 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.00% | +96.73 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 15.89% | +84.11 pp |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 15.89% | +41.80 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 95.66% | 1.18% | +94.49 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 1.18% | -1.18 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 26.89% | -26.89 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 41.85% | +58.15 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 29.00% | -29.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 63.18% | 51.15% | +12.03 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 15.89% | -15.89 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 70.15% | -15.84 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 80.66% | 99.90% | -19.25 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 91.20% | 49.08% | +42.12 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 92.25% | 88.00% | +4.25 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 62.37% | 81.89% | -19.52 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 1.18% | -1.18 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 91.93% | 26.89% | +65.03 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 100.00% | -2.34 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 41.85% | -0.05 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 29.00% | +53.19 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 90.73% | 51.15% | +39.58 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 15.89% | +84.11 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 10.42% | 70.15% | -59.73 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 63.24% | 99.90% | -36.67 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 54.67% | 49.08% | +5.59 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 88.42% | 88.00% | +0.42 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 81.89% | -30.91 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.45% | 1.18% | -0.73 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.54% | 26.89% | +65.65 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 95.92% | 100.00% | -4.08 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 47.25% | 41.85% | +5.40 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 29.00% | +44.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 49.21% | 51.15% | -1.94 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 15.89% | +41.80 pp | ⚠️ ALERT |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 99.21% | 70.15% | +29.06 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 84.40% | 99.90% | -15.50 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 40.00% | 49.08% | -9.07 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 88.00% | -24.84 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 55.94% | 81.89% | -25.95 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 1.18% | -1.18 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 83.52% | 26.89% | +56.62 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 41.85% | -2.74 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 29.00% | +0.41 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 44.12% | 51.15% | -7.03 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 15.89% | -15.89 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 70.15% | +29.72 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 84.11% | 99.90% | -15.79 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 50.00% | 49.08% | +0.92 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.24% | 88.00% | +6.25 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 26.67% | 81.89% | -55.22 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 95.66% | 1.18% | +94.49 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 18.75% | 26.89% | -8.14 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 100.00% | -2.48 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 29.00% | +49.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 87.11% | 51.15% | +35.96 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 15.89% | +24.11 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 71.50% | 99.90% | -28.41 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 65.56% | 49.08% | +16.48 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 81.67% | 88.00% | -6.33 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 72.36% | 81.89% | -9.53 pp | OK |

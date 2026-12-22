# 🔍 Local–Global Class Gap Diagnostic Report: `m5_04_signflip_1of5_fedtrimmed`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **50** (Vòng cuối `Round 8`: **3** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **100.00%** | 14.70% | **+85.30** |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | **57.69%** | 14.70% | **+43.00** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.81%** | 6.08% | **+90.74** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 8.78% | +91.22 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 11.57% | +77.90 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 94.73% | 0.00% | +94.73 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.66% | 0.00% | +89.66 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 0.00% | +73.08 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.69% | +96.22 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 11.57% | +87.64 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 87.15% | 0.00% | +87.15 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 87.30% | 0.00% | +87.30 pp |
| 2 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 3.33% | +93.48 pp |
| 2 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 12.00% | +48.87 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.94% | 8.14% | +82.80 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 14.00% | +65.45 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 93.19% | 8.14% | +85.05 pp |
| 3 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 14.00% | +59.08 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 5.00% | +91.81 pp |
| 3 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 14.00% | +64.26 pp |
| 4 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 91.93% | 14.39% | +77.53 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 95.03% | 14.39% | +80.63 pp |
| 4 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 4.71% | +92.02 pp |
| 5 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 92.26% | 18.09% | +74.17 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.92% | 18.09% | +71.83 pp |
| 5 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 6.08% | +90.74 pp |
| 6 | Client 0 | `Backdoor` | 17.76% | 1.13% | 52.27% | 7.84% | +44.43 pp |
| 6 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 92.26% | 17.90% | +74.36 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 92.80% | 17.90% | +74.90 pp |
| 6 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.46% | 7.84% | +88.62 pp |
| 7 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 93.41% | 19.89% | +73.52 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 86.39% | 19.89% | +66.50 pp |
| 7 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 5.69% | +91.39 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 14.70% | +85.30 pp |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 14.70% | +43.00 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 6.08% | +90.74 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 6.08% | -6.08 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 30.78% | -30.78 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 41.66% | +58.34 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 25.00% | -25.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 25.62% | +74.38 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 63.18% | 55.96% | +7.23 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 14.70% | -14.70 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 59.98% | -5.68 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 81.31% | 99.81% | -18.49 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 94.59% | 50.44% | +44.15 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 88.76% | 86.51% | +2.25 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 63.39% | 81.99% | -18.60 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 6.08% | -6.08 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 90.61% | 30.78% | +59.83 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 100.00% | -2.34 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 41.66% | +0.15 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 25.00% | +57.19 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 25.62% | -25.62 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 81.46% | 55.96% | +25.50 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 14.70% | +85.30 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 8.33% | 59.98% | -51.65 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 35.29% | 99.81% | -64.51 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 50.67% | 50.44% | +0.23 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 94.59% | 86.51% | +8.09 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 52.94% | 81.99% | -29.05 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 6.08% | -6.08 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 89.40% | 30.78% | +58.62 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.96% | 100.00% | -2.04 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 46.15% | 41.66% | +4.50 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 25.00% | +48.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 49.21% | 55.96% | -6.75 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 14.70% | +43.00 pp | ⚠️ ALERT |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 100.00% | 59.98% | +40.02 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 89.68% | 99.81% | -10.13 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 50.44% | -4.98 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 86.51% | -23.35 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 74.75% | 81.99% | -7.24 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 6.08% | -6.08 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 82.42% | 30.78% | +51.64 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 41.66% | -2.55 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 25.00% | +4.41 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 25.62% | -25.62 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 32.35% | 55.96% | -23.60 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 14.70% | -14.70 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.73% | 59.98% | +39.74 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 85.98% | 99.81% | -13.82 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 50.00% | 50.44% | -0.44 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.81% | 86.51% | +7.31 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 46.67% | 81.99% | -35.32 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.81% | 6.08% | +90.74 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 18.75% | 30.78% | -12.03 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 100.00% | -2.48 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 78.26% | 25.00% | +53.26 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 25.62% | +73.59 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 94.74% | 55.96% | +38.79 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 30.00% | 14.70% | +15.30 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 65.70% | 99.81% | -34.11 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 47.78% | 50.44% | -2.66 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 85.56% | 86.51% | -0.95 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 82.44% | 81.99% | +0.45 pp | OK |

# 🔍 Local–Global Class Gap Diagnostic Report: `m2_03_fedprox_mu005`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **33** (Vòng cuối `Round 8`: **3** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | **100.00%** | 19.83% | **+80.17** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.55%** | 0.00% | **+96.55** |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | **99.21%** | 19.83% | **+79.37** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 7.44% | +82.04 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 89.40% | 16.75% | +72.65 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 14.00% | +65.45 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.03% | 15.84% | +81.19 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 96.99% | 15.84% | +81.14 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 0.20% | +96.80 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 91.27% | 7.44% | +83.83 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 14.88% | +74.60 pp |
| 2 | Client 0 | `Uploading` | 17.76% | 24.02% | 92.79% | 19.67% | +73.12 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 17.00% | +62.45 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 7.35% | +50.24 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 90.48% | 14.88% | +75.60 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 17.36% | +72.12 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.32% | 19.51% | +32.81 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 57.82% | 19.51% | +38.32 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 19.51% | +80.08 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 92.86% | 17.36% | +75.50 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 17.36% | +74.71 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 17.36% | +74.75 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.10% | +96.80 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 17.36% | +74.71 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 19.83% | +69.64 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 99.29% | 0.10% | +99.19 pp |
| 7 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 19.83% | +69.64 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.83% | +80.17 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 41.48% | -41.48 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 23.00% | -23.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 19.83% | +80.17 pp | ⚠️ ALERT |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 95.60% | 94.77% | +0.83 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 29.35% | 56.56% | -27.20 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 17.88% | 22.16% | -4.28 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 80.00% | 87.58% | -7.58 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 80.49% | 47.81% | +32.68 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 86.82% | 87.30% | -0.48 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 74.58% | 77.41% | -2.84 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 89.62% | 41.48% | +48.14 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 98.83% | 100.00% | -1.17 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 79.45% | 23.00% | +56.45 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 19.83% | -19.83 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 81.49% | 94.77% | -13.28 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 82.78% | 56.56% | +26.22 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 47.22% | 22.16% | +25.06 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 33.82% | 87.58% | -53.76 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 45.33% | 47.81% | -2.48 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 89.19% | 87.30% | +1.89 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 47.06% | 77.41% | -30.35 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 90.18% | 41.48% | +48.71 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 95.92% | 100.00% | -4.08 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 23.00% | +50.08 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 25.40% | 56.56% | -31.16 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 98.61% | 22.16% | +76.45 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 84.17% | 87.58% | -3.41 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 38.18% | 47.81% | -9.63 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.30% | -24.14 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 49.50% | 77.41% | -27.91 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 37.36% | 41.48% | -4.11 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 23.53% | 23.00% | +0.53 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 19.83% | -19.83 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 29.41% | 56.56% | -27.14 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.73% | 22.16% | +77.56 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 98.83% | 87.58% | +11.25 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 47.81% | +18.86 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 91.80% | 87.30% | +4.50 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 77.41% | -44.08 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 0.00% | 41.48% | -41.48 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 34.78% | 23.00% | +11.78 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 72.09% | 56.56% | +15.53 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 10.00% | 44.39% | -34.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 64.73% | 87.58% | -22.85 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 44.44% | 47.81% | -3.36 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 78.89% | 87.30% | -8.41 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 87.31% | 77.41% | +9.89 pp | OK |

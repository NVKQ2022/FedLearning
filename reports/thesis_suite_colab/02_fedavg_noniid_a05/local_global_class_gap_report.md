# 🔍 Local–Global Class Gap Diagnostic Report: `02_fedavg_noniid_a05`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **24** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **100.00%** | 2.35% | **+97.65** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 14.05% | +75.42 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 90.77% | 15.38% | +75.39 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.61% | 17.80% | +72.81 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 4.17% | +95.83 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 87.17% | 17.80% | +69.37 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.05% | +85.16 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 17.36% | +74.75 pp |
| 2 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 19.60% | +33.38 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 19.60% | +80.40 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.73% | 19.60% | +80.13 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 94.69% | 0.98% | +93.71 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.01% | +80.99 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 0.69% | +96.57 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.01% | +80.20 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 0.88% | +96.11 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.02% | 0.00% | +96.02 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.00% | +96.55 pp |
| 7 | Client 0 | `Ransomware` | 17.76% | 3.84% | 54.30% | 18.04% | +36.26 pp |
| 7 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 18.04% | +81.96 pp |
| 7 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 18.04% | +81.55 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.10% | +96.63 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 100.00% | 2.35% | +97.65 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 4.55% | 2.35% | +2.19 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 100.00% | 51.42% | +48.58 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 71.00% | -71.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 66.67% | 69.57% | -2.90 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.97% | 23.08% | +31.89 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 69.18% | 94.96% | -25.78 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 91.62% | 62.71% | +28.92 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 91.47% | 88.29% | +3.18 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 65.42% | 82.09% | -16.67 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 2.35% | -2.35 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 93.74% | 51.42% | +42.32 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 95.32% | 99.79% | -4.47 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 84.93% | 71.00% | +13.93 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.74% | 94.77% | -0.03 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 89.07% | 69.57% | +19.50 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 9.03% | 23.08% | -14.05 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 63.24% | 94.96% | -31.72 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 53.33% | 62.71% | -9.37 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 88.80% | 88.29% | +0.51 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 82.09% | -31.11 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 2.35% | -2.35 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.41% | 51.42% | +40.99 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.96% | 99.79% | -1.83 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 80.77% | 71.00% | +9.77 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 94.11% | 94.77% | -0.66 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 52.38% | 69.57% | -17.19 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 71.09% | 23.08% | +48.01 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 85.78% | 94.96% | -9.18 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 62.71% | -17.25 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 88.29% | -25.14 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 62.38% | 82.09% | -19.71 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 2.35% | -2.35 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 52.75% | 51.42% | +1.33 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.79% | +0.21 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 71.00% | -41.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 50.00% | 69.57% | -19.57 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 23.08% | +76.79 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 94.16% | 94.96% | -0.80 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 62.71% | +3.96 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 94.39% | 88.29% | +6.09 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 53.33% | 82.09% | -28.76 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 100.00% | 2.35% | +97.65 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 50.00% | 51.42% | -1.42 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 99.79% | -2.27 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 82.61% | 71.00% | +11.61 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 32.54% | 26.45% | +6.09 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 90.36% | 69.57% | +20.79 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 44.39% | -4.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 76.33% | 94.96% | -18.63 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 61.11% | 62.71% | -1.60 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 80.56% | 88.29% | -7.74 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 80.19% | 82.09% | -1.90 pp | OK |

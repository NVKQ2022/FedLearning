# 🔍 Local–Global Class Gap Diagnostic Report: `07_mod3_comm_fp16`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **19** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.35%** | 2.75% | **+94.60** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 12.64% | +38.36 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 94.46% | 12.64% | +81.82 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 95.75% | 12.64% | +83.12 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 56.52% | 12.00% | +44.52 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 18.18% | +81.82 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.10% | +96.80 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.83% | +80.17 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.00% | +97.17 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.83% | +79.37 pp |
| 4 | Client 0 | `Ransomware` | 17.76% | 3.84% | 53.64% | 18.96% | +34.69 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.86% | 18.96% | +80.91 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.99% | 3.82% | +93.17 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.00% | +97.17 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.49% | +96.24 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 2.94% | +93.78 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.35% | 2.75% | +94.60 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 2.75% | -2.75 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 47.92% | -47.92 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 59.00% | -59.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 36.84% | 26.45% | +10.40 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 60.70% | 76.78% | -16.08 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 61.59% | 25.73% | +35.86 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 81.31% | 89.72% | -8.41 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 94.80% | 63.49% | +31.32 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 87.21% | 87.80% | -0.59 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 65.42% | 82.19% | -16.77 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 2.75% | -2.75 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 88.30% | 47.92% | +40.39 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 98.83% | 99.86% | -1.03 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 83.56% | 59.00% | +24.56 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.52% | 94.77% | -0.25 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 89.40% | 76.78% | +12.63 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 14.58% | 25.73% | -11.15 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 66.18% | 89.72% | -23.54 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 58.67% | 63.49% | -4.82 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 91.51% | 87.80% | +3.71 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 82.19% | -31.21 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 2.75% | -2.75 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 92.93% | 47.92% | +45.02 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.28% | 99.86% | -2.58 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 76.92% | 59.00% | +17.92 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 53.97% | 76.78% | -22.81 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 100.00% | 25.73% | +74.27 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 86.01% | 89.72% | -3.71 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 63.49% | -18.03 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.80% | -24.64 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 56.93% | 82.19% | -25.26 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 2.75% | -2.75 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 61.54% | 47.92% | +13.62 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 99.31% | 99.86% | -0.55 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 70.59% | 59.00% | +11.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 64.71% | 76.78% | -12.07 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.59% | 25.73% | +73.86 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 95.56% | 89.72% | +5.84 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 63.49% | +3.18 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.81% | 87.80% | +6.02 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 82.19% | -48.86 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.35% | 2.75% | +94.60 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 50.00% | 47.92% | +2.08 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 34.78% | 59.00% | -24.22 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 69.71% | 76.78% | -7.06 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 20.00% | 44.39% | -24.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 70.05% | 89.72% | -19.67 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 65.28% | 63.49% | +1.79 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 80.56% | 87.80% | -7.24 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 93.12% | 82.19% | +10.93 pp | OK |

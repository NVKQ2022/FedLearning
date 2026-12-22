# 🔍 Local–Global Class Gap Diagnostic Report: `m1_03_dirichlet_a05`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **26** (Vòng cuối `Round 8`: **1** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.55%** | 0.59% | **+95.96** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 14.05% | +78.06 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.33% | 18.59% | +31.74 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.44% | 16.00% | +74.44 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 80.10% | 16.00% | +64.10 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 61.39% | 18.59% | +42.80 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 96.71% | 18.59% | +78.12 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.49% | +96.32 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.05% | +85.16 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 2 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 16.48% | +35.17 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 16.48% | +83.52 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.18% | 16.48% | +82.69 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 99.38% | 2.65% | +96.73 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 18.18% | +81.82 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.32% | 19.87% | +32.45 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 19.87% | +80.13 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.73% | 19.87% | +79.85 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 1.57% | +95.33 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 99.20% | 1.86% | +97.34 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 98.67% | 0.00% | +98.67 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.17% | 0.29% | +96.87 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.55% | 0.59% | +95.96 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.59% | -0.59 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 100.00% | 50.00% | +50.00 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 62.00% | -62.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 67.66% | 70.97% | -3.31 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 54.30% | 24.73% | +29.58 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 74.75% | 96.12% | -21.37 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 94.91% | 49.85% | +45.06 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 89.15% | 87.30% | +1.85 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 63.39% | 82.09% | -18.70 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.59% | -0.59 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 94.89% | 50.00% | +44.89 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 96.49% | 99.86% | -3.37 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 79.45% | 62.00% | +17.45 pp | OK |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.52% | 94.77% | -0.25 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 87.42% | 70.97% | +16.45 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 15.97% | 24.73% | -8.75 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 30.88% | 96.12% | -65.24 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 61.33% | 49.85% | +11.48 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 91.51% | 87.30% | +4.20 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 50.98% | 82.09% | -31.11 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.59% | -0.59 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 88.87% | 50.00% | +38.87 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.28% | 99.86% | -2.58 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 80.77% | 62.00% | +18.77 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 94.77% | -13.95 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 52.38% | 70.97% | -18.59 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 44.39% | +13.30 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 98.81% | 24.73% | +74.09 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 85.55% | 96.12% | -10.57 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 49.85% | -4.40 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.30% | -24.14 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 78.22% | 82.09% | -3.87 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.59% | -0.59 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 39.56% | 50.00% | -10.44 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 29.41% | 62.00% | -32.59 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 26.45% | -26.45 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 67.65% | 70.97% | -3.32 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.86% | 24.73% | +75.14 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 99.07% | 96.12% | +2.95 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 49.85% | +16.81 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.38% | 87.30% | +6.08 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 40.00% | 82.09% | -42.09 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.55% | 0.59% | +95.96 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 18.75% | 50.00% | -31.25 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 99.86% | +0.14 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 34.78% | 62.00% | -27.22 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 26.45% | +72.76 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 94.24% | 70.97% | +23.27 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 0.00% | 44.39% | -44.39 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 64.73% | 96.12% | -31.39 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 47.50% | 49.85% | -2.35 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 81.11% | 87.30% | -6.19 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 82.44% | 82.09% | +0.35 pp | OK |

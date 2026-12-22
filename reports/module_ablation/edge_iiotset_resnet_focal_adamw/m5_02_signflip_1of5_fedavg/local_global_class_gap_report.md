# 🔍 Local–Global Class Gap Diagnostic Report: `m5_02_signflip_1of5_fedavg`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **88** (Vòng cuối `Round 8`: **8** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | **50.99%** | 18.77% | **+32.22** |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | **87.64%** | 0.00% | **+87.64** |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | **79.45%** | 12.00% | **+67.45** |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | **90.58%** | 0.00% | **+90.58** |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | **97.03%** | 18.77% | **+78.26** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **97.40%** | 18.77% | **+78.62** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.28% | 0.00% | +90.28 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 1 | Client 1 | `Password` | 21.87% | 6.24% | 73.51% | 14.51% | +59.00 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 87.83% | 0.00% | +87.83 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 0.00% | +73.08 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 96.63% | 0.09% | +96.54 pp |
| 1 | Client 3 | `DDoS_HTTP` | 18.14% | 2.28% | 78.02% | 0.00% | +78.02 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.81% | 0.09% | +97.72 pp |
| 1 | Client 4 | `Password` | 22.89% | 15.81% | 81.10% | 14.51% | +66.59 pp |
| 2 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 16.53% | +72.94 pp |
| 2 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 0.09% | +51.56 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.94% | 0.00% | +90.94 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 2 | Client 1 | `Password` | 21.87% | 6.24% | 68.21% | 14.71% | +53.50 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.14% | 0.00% | +89.14 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 60.99% | 0.09% | +60.90 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.67% | 0.09% | +97.58 pp |
| 2 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 0.00% | +82.61 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 16.53% | +82.68 pp |
| 2 | Client 4 | `Password` | 22.89% | 15.81% | 80.73% | 14.71% | +66.01 pp |
| 3 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 99.53% | 0.00% | +99.53 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 17.36% | +82.64 pp |
| 3 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 6.04% | +46.94 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.29% | 0.00% | +89.29 pp |
| 3 | Client 1 | `DDoS_TCP` | 21.87% | 14.90% | 96.39% | 0.00% | +96.39 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 85.34% | 0.00% | +85.34 pp |
| 3 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 67.92% | 6.04% | +61.88 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 96.44% | 6.04% | +90.39 pp |
| 3 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 86.96% | 12.00% | +74.96 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 4 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 18.18% | +81.82 pp |
| 4 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 6.04% | +44.95 pp |
| 4 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 86.49% | 0.00% | +86.49 pp |
| 4 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 86.78% | 0.00% | +86.78 pp |
| 4 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.43% | 6.04% | +91.38 pp |
| 4 | Client 3 | `DDoS_HTTP` | 18.14% | 2.28% | 58.24% | 0.00% | +58.24 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.95% | 6.04% | +91.90 pp |
| 4 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 12.00% | +66.26 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp |
| 5 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 19.01% | +80.99 pp |
| 5 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 86.66% | 0.00% | +86.66 pp |
| 5 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 80.82% | 12.00% | +68.82 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 80.63% | 0.00% | +80.63 pp |
| 5 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 5 | Client 2 | `Ransomware` | 19.34% | 11.82% | 98.81% | 6.04% | +92.77 pp |
| 5 | Client 3 | `DDoS_HTTP` | 18.14% | 2.28% | 60.44% | 0.00% | +60.44 pp |
| 5 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.95% | 6.04% | +91.90 pp |
| 5 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 12.00% | +66.26 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 19.01% | +80.20 pp |
| 6 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 18.18% | +81.82 pp |
| 6 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.79% | 0.00% | +89.79 pp |
| 6 | Client 1 | `DDoS_TCP` | 21.87% | 14.90% | 91.94% | 0.00% | +91.94 pp |
| 6 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 83.64% | 0.00% | +83.64 pp |
| 6 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 6 | Client 3 | `DDoS_HTTP` | 18.14% | 2.28% | 58.24% | 0.00% | +58.24 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp |
| 7 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.62% | 0.00% | +89.62 pp |
| 7 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 90.58% | 0.00% | +90.58 pp |
| 7 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 7 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 56.52% | 12.00% | +44.52 pp |
| 8 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 18.77% | +32.22 pp |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 87.64% | 0.00% | +87.64 pp |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 90.58% | 0.00% | +90.58 pp |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.03% | 18.77% | +78.26 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 18.77% | +78.62 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 92.55% | -92.55 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 12.00% | -12.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 100.00% | 25.62% | +74.38 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 82.84% | -2.62 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 59.70% | 37.34% | +22.36 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 50.99% | 18.77% | +32.22 pp | ⚠️ ALERT |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 55.74% | 96.51% | -40.77 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 93.00% | 48.69% | +44.32 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 91.47% | 80.85% | +10.62 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 54.58% | 83.88% | -29.30 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 92.55% | -92.55 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 87.64% | 0.00% | +87.64 pp | ⚠️ ALERT |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 94.15% | 100.00% | -5.85 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 33.06% | 0.00% | +33.06 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp | ⚠️ ALERT |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 25.62% | -25.62 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 82.84% | +11.57 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 87.42% | 37.34% | +50.08 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 3.47% | 18.77% | -15.30 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 45.59% | 96.51% | -50.92 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 56.00% | 48.69% | +7.31 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 85.33% | 80.85% | +4.47 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 49.02% | 83.88% | -34.86 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 92.55% | -92.55 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 90.58% | 0.00% | +90.58 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 0.00% | +48.35 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 26.92% | 12.00% | +14.92 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.82% | 82.84% | -2.02 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 44.44% | 37.34% | +7.11 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 97.03% | 18.77% | +78.26 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 83.49% | 96.51% | -13.02 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 48.69% | -3.23 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 80.85% | -17.70 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 76.24% | 83.88% | -7.64 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 92.55% | -92.55 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 20.88% | 0.00% | +20.88 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 38.61% | 0.00% | +38.61 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 23.53% | 12.00% | +11.53 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 25.62% | -25.62 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.08% | 82.84% | -0.76 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 29.41% | 37.34% | -7.93 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 97.40% | 18.77% | +78.62 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 99.53% | 96.51% | +3.02 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 66.67% | 48.69% | +17.98 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 95.11% | 80.85% | +14.25 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 40.00% | 83.88% | -43.88 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.55% | 92.55% | +4.00 pp | OK |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 25.00% | 0.00% | +25.00 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 34.78% | 12.00% | +22.78 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 25.62% | +73.59 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 82.84% | +0.32 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 84.11% | 37.34% | +46.77 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 63.29% | 96.51% | -33.22 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 69.17% | 48.69% | +20.48 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 80.56% | 80.85% | -0.30 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 79.12% | 83.88% | -4.76 pp | OK |

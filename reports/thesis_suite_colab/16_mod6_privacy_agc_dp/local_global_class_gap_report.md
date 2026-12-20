# 🔍 Local–Global Class Gap Diagnostic Report: `16_mod6_privacy_agc_dp`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **114** (Vòng cuối `Round 8`: **11** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | **52.32%** | 12.36% | **+39.96** |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | **89.46%** | 15.53% | **+73.93** |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | **82.19%** | 16.00% | **+66.19** |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **57.59%** | 0.00% | **+57.59** |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | **91.62%** | 15.53% | **+76.09** |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | **73.08%** | 16.00% | **+57.08** |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | **57.69%** | 0.00% | **+57.69** |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | **63.76%** | 12.36% | **+51.40** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **99.45%** | 12.36% | **+87.09** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **96.81%** | 0.00% | **+96.81** |
| 8 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | **73.91%** | 16.00% | **+57.91** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 1.95% | +98.05 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 2.48% | +89.63 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.32% | 16.85% | +35.47 pp |
| 1 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 72.46% | 16.49% | +55.97 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 68.81% | 0.00% | +68.81 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.94% | 1.33% | +89.61 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 80.82% | 0.00% | +80.82 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 9.73% | +90.27 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 91.36% | 1.33% | +90.04 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 0.00% | +73.08 pp |
| 1 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 9.73% | +47.96 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 64.16% | 16.85% | +47.31 pp |
| 1 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 83.26% | 16.49% | +66.77 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 98.77% | 16.85% | +81.92 pp |
| 1 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 99.77% | 16.49% | +83.28 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 56.52% | 0.00% | +56.52 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 2.48% | +89.58 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 71.41% | 0.00% | +71.41 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 2.48% | +89.63 pp |
| 2 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 72.79% | 17.56% | +55.23 pp |
| 2 | Client 0 | `XSS` | 17.76% | 7.52% | 61.36% | 0.00% | +61.36 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 88.96% | 0.00% | +88.96 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 12.00% | +67.45 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 88.74% | 0.00% | +88.74 pp |
| 2 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 57.69% | 12.00% | +45.69 pp |
| 2 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 2 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 83.72% | 17.56% | +66.16 pp |
| 2 | Client 2 | `XSS` | 19.34% | 4.74% | 62.38% | 0.00% | +62.38 pp |
| 2 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 100.00% | 17.56% | +82.44 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 2 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 12.00% | +48.87 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 2.48% | +96.73 pp |
| 2 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 59.42% | 17.56% | +41.86 pp |
| 2 | Client 4 | `XSS` | 22.89% | 16.67% | 66.55% | 0.00% | +66.55 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 4.13% | +85.34 pp |
| 3 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 72.79% | 16.49% | +56.30 pp |
| 3 | Client 0 | `XSS` | 17.76% | 7.52% | 50.17% | 0.00% | +50.17 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 92.26% | 0.09% | +92.16 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 92.67% | 0.09% | +92.58 pp |
| 3 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 50.00% | 0.00% | +50.00 pp |
| 3 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 82.57% | 16.49% | +66.08 pp |
| 3 | Client 2 | `XSS` | 19.34% | 4.74% | 51.98% | 0.00% | +51.98 pp |
| 3 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 100.00% | 16.49% | +83.51 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.08% | 0.00% | +97.08 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 4.13% | +95.07 pp |
| 3 | Client 4 | `XSS` | 22.89% | 16.67% | 83.39% | 0.00% | +83.39 pp |
| 4 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 4.13% | +85.34 pp |
| 4 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 73.11% | 15.13% | +57.98 pp |
| 4 | Client 0 | `XSS` | 17.76% | 7.52% | 63.05% | 13.93% | +49.12 pp |
| 4 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.44% | 2.46% | +87.98 pp |
| 4 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 83.56% | 12.00% | +71.56 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 87.96% | 2.46% | +85.50 pp |
| 4 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 84.17% | 15.13% | +69.04 pp |
| 4 | Client 2 | `XSS` | 19.34% | 4.74% | 59.90% | 13.93% | +45.97 pp |
| 4 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 99.30% | 15.13% | +84.17 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.64% | 0.00% | +96.64 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 4.13% | +95.07 pp |
| 4 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 72.95% | 15.13% | +57.82 pp |
| 4 | Client 4 | `XSS` | 22.89% | 16.67% | 84.46% | 13.93% | +70.53 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 4.13% | +95.87 pp |
| 5 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 64.59% | 15.91% | +48.68 pp |
| 5 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.61% | 5.87% | +84.74 pp |
| 5 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 84.93% | 12.00% | +72.93 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 90.44% | 5.87% | +84.57 pp |
| 5 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 84.40% | 15.91% | +68.50 pp |
| 5 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 99.77% | 15.91% | +83.86 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.00% | +96.73 pp |
| 5 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 12.00% | +70.61 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 4.13% | +95.07 pp |
| 5 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 66.18% | 15.91% | +50.28 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 16.53% | +83.47 pp |
| 6 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 19.14% | +33.84 pp |
| 6 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 75.74% | 17.17% | +58.57 pp |
| 6 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 87.97% | 10.98% | +76.99 pp |
| 6 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 88.48% | 10.98% | +77.50 pp |
| 6 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 65.38% | 12.00% | +53.38 pp |
| 6 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 50.00% | 0.00% | +50.00 pp |
| 6 | Client 2 | `Ransomware` | 19.34% | 11.82% | 99.41% | 19.14% | +80.27 pp |
| 6 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 84.17% | 17.17% | +67.01 pp |
| 6 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 19.14% | +80.45 pp |
| 6 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 95.79% | 17.17% | +78.63 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 6 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 12.00% | +70.61 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 16.53% | +82.68 pp |
| 6 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 54.11% | 17.17% | +36.94 pp |
| 7 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 15.70% | +84.30 pp |
| 7 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.62% | 14.30% | +75.32 pp |
| 7 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 12.00% | +70.19 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 86.39% | 14.30% | +72.09 pp |
| 7 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 12.00% | +61.08 pp |
| 7 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.37% | 0.00% | +96.37 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 15.70% | +83.50 pp |
| 8 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.32% | 12.36% | +39.96 pp |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.46% | 15.53% | +73.93 pp |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 16.00% | +66.19 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 91.62% | 15.53% | +76.09 pp |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 16.00% | +57.08 pp |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 8 | Client 2 | `Ransomware` | 19.34% | 11.82% | 63.76% | 12.36% | +51.40 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.45% | 12.36% | +87.09 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 8 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 73.91% | 16.00% | +57.91 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 15.53% | -15.53 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 16.00% | -16.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 92.11% | 89.26% | +2.85 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 29.85% | 92.89% | -63.04 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.32% | 12.36% | +39.96 pp | ⚠️ ALERT |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 80.66% | 23.28% | +57.38 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 83.67% | 58.71% | +24.95 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 90.70% | 84.03% | +6.67 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 68.81% | 51.24% | +17.57 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 89.46% | 15.53% | +73.93 pp | ⚠️ ALERT |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 94.15% | 100.00% | -5.85 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 82.19% | 16.00% | +66.19 pp | ⚠️ ALERT |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 89.26% | -89.26 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 94.77% | -0.36 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 69.21% | 92.89% | -23.69 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 10.42% | 12.36% | -1.95 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 64.71% | 23.28% | +41.43 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 54.67% | 58.71% | -4.05 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 91.12% | 84.03% | +7.09 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 47.06% | 51.24% | -4.18 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 91.62% | 15.53% | +76.09 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.28% | 100.00% | -2.72 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 48.35% | 100.00% | -51.65 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 16.00% | +57.08 pp | ⚠️ ALERT |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 94.18% | 94.77% | -0.60 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 28.57% | 92.89% | -64.32 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp | ⚠️ ALERT |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 63.76% | 12.36% | +51.40 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 81.42% | 23.28% | +58.14 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 45.45% | 58.71% | -13.26 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 84.03% | -20.87 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 52.48% | 51.24% | +1.23 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 48.35% | 15.53% | +32.82 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 23.53% | 16.00% | +7.53 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 89.26% | -89.26 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.08% | 94.77% | -12.69 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 26.47% | 92.89% | -66.42 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.45% | 12.36% | +87.09 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 97.20% | 23.28% | +73.92 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 0.00% | 58.71% | -58.71 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.24% | 84.03% | +9.21 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 33.33% | 51.24% | -17.91 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 18.75% | 15.53% | +3.22 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 100.00% | -2.48 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 73.91% | 16.00% | +57.91 pp | ⚠️ ALERT |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 96.03% | 89.26% | +6.78 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 93.24% | 92.89% | +0.35 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 20.00% | 0.00% | +20.00 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 62.80% | 23.28% | +39.52 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 46.94% | 58.71% | -11.77 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 81.11% | 84.03% | -2.92 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 81.73% | 51.24% | +30.49 pp | OK |

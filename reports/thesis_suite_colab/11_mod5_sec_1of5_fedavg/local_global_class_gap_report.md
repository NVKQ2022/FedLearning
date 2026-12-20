# 🔍 Local–Global Class Gap Diagnostic Report: `11_mod5_sec_1of5_fedavg`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **154** (Vòng cuối `Round 8`: **18** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | **99.68%** | 0.00% | **+99.68** |
| 8 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **97.07%** | 0.00% | **+97.07** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **95.97%** | 3.14% | **+92.84** |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | **50.74%** | 0.00% | **+50.74** |
| 8 | Client 1 | `Normal` | 35.16% | 11.57% | **81.85%** | 17.16% | **+64.69** |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | **69.56%** | 0.00% | **+69.56** |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | **77.62%** | 0.00% | **+77.62** |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | **99.77%** | 1.23% | **+98.54** |
| 8 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 2 | `Normal` | 19.81% | 51.20% | **94.87%** | 17.16% | **+77.71** |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | **100.00%** | 10.63% | **+89.37** |
| 8 | Client 3 | `Normal` | 13.55% | 3.81% | **82.46%** | 17.16% | **+65.30** |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | **95.32%** | 0.00% | **+95.32** |
| 8 | Client 3 | `XSS` | 13.55% | 12.95% | **83.76%** | 7.56% | **+76.20** |
| 8 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `Normal` | 16.49% | 4.07% | **80.99%** | 17.16% | **+63.83** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **99.27%** | 4.67% | **+94.60** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 98.40% | 0.00% | +98.40 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 17.18% | +40.38 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.12% | 0.00% | +52.12 pp |
| 1 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 79.04% | 0.00% | +79.04 pp |
| 1 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 75.74% | 0.00% | +75.74 pp |
| 1 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 88.38% | 0.00% | +88.38 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 90.47% | 0.00% | +90.47 pp |
| 1 | Client 1 | `XSS` | 35.16% | 12.45% | 83.17% | 0.00% | +83.17 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 1 | Client 2 | `Normal` | 19.81% | 51.20% | 99.96% | 0.00% | +99.96 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 17.18% | +82.82 pp |
| 1 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 0.00% | +82.46 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.70% | 0.00% | +89.70 pp |
| 1 | Client 3 | `XSS` | 13.55% | 12.95% | 99.48% | 0.00% | +99.48 pp |
| 1 | Client 4 | `MITM` | 16.49% | 4.50% | 94.81% | 0.00% | +94.81 pp |
| 1 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 95.51% | 0.00% | +95.51 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.32% | 0.00% | +53.32 pp |
| 2 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 73.60% | 0.00% | +73.60 pp |
| 2 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 2 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 5.02% | +76.83 pp |
| 2 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 77.61% | 0.00% | +77.61 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 90.58% | 0.00% | +90.58 pp |
| 2 | Client 1 | `XSS` | 35.16% | 12.45% | 81.65% | 0.00% | +81.65 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 2 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 5.02% | +89.85 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Normal` | 13.55% | 3.81% | 83.33% | 5.02% | +78.31 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 90.16% | 0.00% | +90.16 pp |
| 2 | Client 3 | `XSS` | 13.55% | 12.95% | 99.74% | 0.00% | +99.74 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 4.13% | +95.87 pp |
| 2 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 5.02% | +75.97 pp |
| 2 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 95.83% | 0.00% | +95.83 pp |
| 3 | Client 0 | `MITM` | 14.99% | 0.19% | 83.33% | 4.13% | +79.20 pp |
| 3 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 0.00% | +55.12 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.18% | 0.00% | +97.18 pp |
| 3 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 71.78% | 0.00% | +71.78 pp |
| 3 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 74.26% | 0.00% | +74.26 pp |
| 3 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 17.16% | +64.69 pp |
| 3 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 84.81% | 0.00% | +84.81 pp |
| 3 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 82.98% | 0.00% | +82.98 pp |
| 3 | Client 1 | `XSS` | 35.16% | 12.45% | 85.36% | 0.00% | +85.36 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 17.16% | +77.71 pp |
| 3 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `Normal` | 13.55% | 3.81% | 96.49% | 17.16% | +79.33 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 93.42% | 6.96% | +86.46 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.23% | 0.00% | +89.23 pp |
| 3 | Client 3 | `XSS` | 13.55% | 12.95% | 99.74% | 0.00% | +99.74 pp |
| 3 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 4.13% | +88.72 pp |
| 3 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 17.16% | +63.83 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 6.96% | +84.38 pp |
| 4 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 97.44% | 0.00% | +97.44 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 94.42% | 0.00% | +94.42 pp |
| 4 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 70.96% | 0.00% | +70.96 pp |
| 4 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 4 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 17.61% | +64.24 pp |
| 4 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 82.37% | 0.00% | +82.37 pp |
| 4 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.54% | 0.00% | +88.54 pp |
| 4 | Client 1 | `XSS` | 35.16% | 12.45% | 76.52% | 1.89% | +74.63 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 17.61% | +77.26 pp |
| 4 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 17.61% | +64.84 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 16.58% | +80.79 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 88.06% | 0.00% | +88.06 pp |
| 4 | Client 3 | `XSS` | 13.55% | 12.95% | 99.74% | 1.89% | +97.85 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 9.92% | +82.94 pp |
| 4 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 17.61% | +63.37 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 16.58% | +74.76 pp |
| 5 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 99.68% | 0.00% | +99.68 pp |
| 5 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 5.66% | +94.34 pp |
| 5 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 53.17% | 0.00% | +53.17 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.42% | 0.00% | +97.42 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 95.97% | 0.00% | +95.97 pp |
| 5 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 5 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 5.97% | +75.88 pp |
| 5 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 84.39% | 0.00% | +84.39 pp |
| 5 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 83.94% | 0.00% | +83.94 pp |
| 5 | Client 1 | `XSS` | 35.16% | 12.45% | 76.90% | 15.72% | +61.18 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 5.66% | +94.34 pp |
| 5 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 5.97% | +88.90 pp |
| 5 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Normal` | 13.55% | 3.81% | 83.33% | 5.97% | +77.37 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 17.31% | +78.74 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 90.40% | 0.00% | +90.40 pp |
| 5 | Client 3 | `XSS` | 13.55% | 12.95% | 94.07% | 15.72% | +78.35 pp |
| 5 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 5.66% | +94.34 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 2.48% | +90.38 pp |
| 5 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 5.97% | +75.02 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 17.31% | +74.03 pp |
| 6 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 91.99% | 0.00% | +91.99 pp |
| 6 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.42% | 0.00% | +97.42 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 95.76% | 0.00% | +95.76 pp |
| 6 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 6 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 75.86% | 0.00% | +75.86 pp |
| 6 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 85.12% | 0.00% | +85.12 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 1.23% | +98.77 pp |
| 6 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 90.79% | 2.66% | +88.13 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 91.57% | 0.00% | +91.57 pp |
| 6 | Client 3 | `XSS` | 13.55% | 12.95% | 90.46% | 7.36% | +83.10 pp |
| 6 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.53% | 2.66% | +96.88 pp |
| 7 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 96.15% | 0.00% | +96.15 pp |
| 7 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.14% | 0.00% | +97.14 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.20% | 0.00% | +51.20 pp |
| 7 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 7 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 5.31% | +76.54 pp |
| 7 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 97.69% | 0.00% | +97.69 pp |
| 7 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 83.94% | 0.00% | +83.94 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.77% | 0.00% | +99.77 pp |
| 7 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 5.31% | +89.56 pp |
| 7 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 5.31% | +77.15 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.51% | 0.00% | +92.51 pp |
| 7 | Client 3 | `XSS` | 13.55% | 12.95% | 93.81% | 14.93% | +78.89 pp |
| 7 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 5.31% | +75.68 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.33% | 5.04% | +94.30 pp |
| 8 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 99.68% | 0.00% | +99.68 pp |
| 8 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.07% | 0.00% | +97.07 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 95.97% | 3.14% | +92.84 pp |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 8 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 17.16% | +64.69 pp |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 69.56% | 0.00% | +69.56 pp |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 77.62% | 0.00% | +77.62 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.77% | 1.23% | +98.54 pp |
| 8 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 17.16% | +77.71 pp |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 10.63% | +89.37 pp |
| 8 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 17.16% | +65.30 pp |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 95.32% | 0.00% | +95.32 pp |
| 8 | Client 3 | `XSS` | 13.55% | 12.95% | 83.76% | 7.56% | +76.20 pp |
| 8 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 17.16% | +63.83 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.27% | 4.67% | +94.60 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 96.03% | +3.97 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 99.68% | 0.00% | +99.68 pp | ⚠️ ALERT |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 10.34% | 40.74% | -30.40 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 23.90% | 10.63% | +13.28 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 4.67% | -4.67 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 97.07% | 0.00% | +97.07 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 7.56% | -7.56 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 95.97% | 3.14% | +92.84 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 14.36% | 1.23% | +13.13 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 0.00% | 96.03% | -96.03 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 39.31% | 0.00% | +39.31 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 17.16% | +64.69 pp | ⚠️ ALERT |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 0.00% | 40.74% | -40.74 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 4.67% | -4.67 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 69.56% | 0.00% | +69.56 pp | ⚠️ ALERT |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 77.62% | 0.00% | +77.62 pp | ⚠️ ALERT |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 34.03% | 7.56% | +26.47 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.77% | 1.23% | +98.54 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 100.00% | 96.03% | +3.97 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 94.87% | 17.16% | +77.71 pp | ⚠️ ALERT |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 10.63% | +89.37 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 0.00% | 7.56% | -7.56 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 1.23% | -1.23 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 96.03% | +3.97 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 82.46% | 17.16% | +65.30 pp | ⚠️ ALERT |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 43.42% | 4.67% | +38.75 pp | OK |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 95.32% | 0.00% | +95.32 pp | ⚠️ ALERT |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 83.76% | 7.56% | +76.20 pp | ⚠️ ALERT |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 3.14% | -3.14 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 18.83% | 0.00% | +18.83 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 17.16% | +63.83 pp | ⚠️ ALERT |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 40.74% | +59.26 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 99.27% | 4.67% | +94.60 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 0.00% | +0.00 pp | OK |

# 🔍 Local–Global Class Gap Diagnostic Report: `m5_05_signflip_3of5_fedmedian`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **247** (Vòng cuối `Round 8`: **24** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `Normal` | 17.76% | 2.33% | **76.92%** | 0.00% | **+76.92** |
| 8 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | **89.53%** | 0.00% | **+89.53** |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | **90.61%** | 0.00% | **+90.61** |
| 8 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | **97.66%** | 0.00% | **+97.66** |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | **56.16%** | 0.00% | **+56.16** |
| 8 | Client 1 | `Normal` | 21.87% | 18.89% | **94.41%** | 0.00% | **+94.41** |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **96.35%** | 0.00% | **+96.35** |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | **88.61%** | 0.00% | **+88.61** |
| 8 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | **91.83%** | 0.00% | **+91.83** |
| 8 | Client 2 | `Normal` | 19.34% | 34.17% | **80.41%** | 0.00% | **+80.41** |
| 8 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 3 | `Normal` | 18.14% | 11.27% | **82.08%** | 0.00% | **+82.08** |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | **54.93%** | 0.00% | **+54.93** |
| 8 | Client 3 | `SQL_injection` | 18.14% | 10.67% | **90.19%** | 0.00% | **+90.19** |
| 8 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | **93.81%** | 0.00% | **+93.81** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.43%** | 0.00% | **+97.43** |
| 8 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `Normal` | 22.89% | 9.62% | **83.16%** | 0.00% | **+83.16** |
| 8 | Client 4 | `XSS` | 22.89% | 16.67% | **98.93%** | 0.00% | **+98.93** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 0.83% | +88.65 pp |
| 1 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 0.00% | +80.22 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 0.00% | +51.66 pp |
| 1 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 60.66% | 0.00% | +60.66 pp |
| 1 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 86.82% | 0.00% | +86.82 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 61.02% | 9.75% | +51.27 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 88.30% | 0.00% | +88.30 pp |
| 1 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 93.57% | 0.00% | +93.57 pp |
| 1 | Client 1 | `DDoS_TCP` | 21.87% | 14.90% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `DDoS_UDP` | 21.87% | 0.94% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 1 | Client 1 | `Normal` | 21.87% | 18.89% | 81.49% | 0.00% | +81.49 pp |
| 1 | Client 1 | `Password` | 21.87% | 6.24% | 84.77% | 0.20% | +84.57 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 88.03% | 0.00% | +88.03 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 91.23% | 0.00% | +91.23 pp |
| 1 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 96.60% | 0.00% | +96.60 pp |
| 1 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 0.00% | +73.08 pp |
| 1 | Client 2 | `Normal` | 19.34% | 34.17% | 80.82% | 0.00% | +80.82 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 97.23% | 0.00% | +97.23 pp |
| 1 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 84.17% | 0.00% | +84.17 pp |
| 1 | Client 2 | `Vulnerability_scanner` | 19.34% | 0.44% | 52.63% | 0.00% | +52.63 pp |
| 1 | Client 2 | `XSS` | 19.34% | 4.74% | 50.00% | 9.75% | +40.25 pp |
| 1 | Client 3 | `DDoS_HTTP` | 18.14% | 2.28% | 59.34% | 0.00% | +59.34 pp |
| 1 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 98.08% | 0.00% | +98.08 pp |
| 1 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 87.15% | 0.00% | +87.15 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 93.53% | 0.00% | +93.53 pp |
| 1 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 98.35% | 0.00% | +98.35 pp |
| 1 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 52.17% | 0.00% | +52.17 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 98.41% | 0.83% | +97.59 pp |
| 1 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 1 | Client 4 | `Password` | 22.89% | 15.81% | 79.22% | 0.20% | +79.02 pp |
| 1 | Client 4 | `SQL_injection` | 22.89% | 4.10% | 55.56% | 0.00% | +55.56 pp |
| 1 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 77.22% | 0.00% | +77.22 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 66.43% | 9.75% | +56.68 pp |
| 2 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 0.00% | +80.22 pp |
| 2 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 63.28% | 0.00% | +63.28 pp |
| 2 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 86.05% | 0.00% | +86.05 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 82.70% | 0.00% | +82.70 pp |
| 2 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 97.66% | 0.00% | +97.66 pp |
| 2 | Client 1 | `DDoS_UDP` | 21.87% | 0.94% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 2 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 0.00% | +94.41 pp |
| 2 | Client 1 | `Password` | 21.87% | 6.24% | 60.93% | 0.00% | +60.93 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 90.35% | 0.00% | +90.35 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 81.02% | 0.00% | +81.02 pp |
| 2 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `Normal` | 19.34% | 34.17% | 80.82% | 0.00% | +80.82 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 95.45% | 0.00% | +95.45 pp |
| 2 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 83.26% | 0.00% | +83.26 pp |
| 2 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Normal` | 18.14% | 11.27% | 82.30% | 0.00% | +82.30 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 95.07% | 0.00% | +95.07 pp |
| 2 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 86.92% | 0.00% | +86.92 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 91.22% | 0.00% | +91.22 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 2.75% | +94.16 pp |
| 2 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 2 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 2 | Client 4 | `Password` | 22.89% | 15.81% | 74.59% | 0.00% | +74.59 pp |
| 2 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 81.11% | 0.00% | +81.11 pp |
| 2 | Client 4 | `XSS` | 22.89% | 16.67% | 69.28% | 0.00% | +69.28 pp |
| 3 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 0.00% | +89.47 pp |
| 3 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 0.00% | +80.22 pp |
| 3 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 63.28% | 0.00% | +63.28 pp |
| 3 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 89.15% | 0.00% | +89.15 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 97.03% | 0.00% | +97.03 pp |
| 3 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 97.66% | 0.00% | +97.66 pp |
| 3 | Client 1 | `DDoS_UDP` | 21.87% | 0.94% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 0.00% | +79.45 pp |
| 3 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 0.00% | +94.41 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 87.26% | 0.00% | +87.26 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 98.43% | 0.00% | +98.43 pp |
| 3 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `Normal` | 19.34% | 34.17% | 80.82% | 0.00% | +80.82 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 92.31% | 0.00% | +92.31 pp |
| 3 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.45% | 0.00% | +99.45 pp |
| 3 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 83.18% | 0.00% | +83.18 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 91.65% | 0.00% | +91.65 pp |
| 3 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 3 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 3 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 79.44% | 0.00% | +79.44 pp |
| 3 | Client 4 | `XSS` | 22.89% | 16.67% | 98.10% | 0.00% | +98.10 pp |
| 4 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 0.00% | +80.22 pp |
| 4 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 59.67% | 0.00% | +59.67 pp |
| 4 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 89.15% | 0.00% | +89.15 pp |
| 4 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 97.69% | 0.00% | +97.69 pp |
| 4 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 1 | `DDoS_UDP` | 21.87% | 0.94% | 97.78% | 0.00% | +97.78 pp |
| 4 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 0.00% | +94.41 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 64.09% | 0.00% | +64.09 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 95.55% | 0.00% | +95.55 pp |
| 4 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `Normal` | 19.34% | 34.17% | 93.84% | 0.00% | +93.84 pp |
| 4 | Client 2 | `Ransomware` | 19.34% | 11.82% | 64.36% | 0.00% | +64.36 pp |
| 4 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 92.31% | 0.00% | +92.31 pp |
| 4 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 95.62% | 0.00% | +95.62 pp |
| 4 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 87.05% | 0.00% | +87.05 pp |
| 4 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 96.69% | 0.00% | +96.69 pp |
| 4 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 60.87% | 0.00% | +60.87 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 4 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 4 | Client 4 | `Password` | 22.89% | 15.81% | 80.85% | 0.00% | +80.85 pp |
| 4 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 72.22% | 0.00% | +72.22 pp |
| 4 | Client 4 | `XSS` | 22.89% | 16.67% | 63.82% | 0.00% | +63.82 pp |
| 5 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 86.84% | 0.00% | +86.84 pp |
| 5 | Client 0 | `Normal` | 17.76% | 2.33% | 80.22% | 0.16% | +80.06 pp |
| 5 | Client 0 | `SQL_injection` | 17.76% | 7.76% | 56.72% | 0.00% | +56.72 pp |
| 5 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 88.76% | 0.00% | +88.76 pp |
| 5 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 95.39% | 0.00% | +95.39 pp |
| 5 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 1 | `DDoS_TCP` | 21.87% | 14.90% | 86.25% | 0.00% | +86.25 pp |
| 5 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 0.16% | +94.25 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 5 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 81.47% | 0.00% | +81.47 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 89.92% | 0.00% | +89.92 pp |
| 5 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `Normal` | 19.34% | 34.17% | 93.77% | 0.16% | +93.60 pp |
| 5 | Client 2 | `Ransomware` | 19.34% | 11.82% | 61.78% | 0.00% | +61.78 pp |
| 5 | Client 2 | `SQL_injection` | 19.34% | 10.21% | 50.00% | 0.00% | +50.00 pp |
| 5 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.16% | +81.92 pp |
| 5 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.53% | 0.00% | +97.53 pp |
| 5 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 91.59% | 0.00% | +91.59 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 86.91% | 0.00% | +86.91 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 2.65% | +94.17 pp |
| 5 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 0.00% | +92.06 pp |
| 5 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.16% | +83.00 pp |
| 5 | Client 4 | `Password` | 22.89% | 15.81% | 50.19% | 0.00% | +50.19 pp |
| 5 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 68.89% | 0.00% | +68.89 pp |
| 5 | Client 4 | `XSS` | 22.89% | 16.67% | 85.65% | 0.00% | +85.65 pp |
| 6 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `Normal` | 17.76% | 2.33% | 71.43% | 0.00% | +71.43 pp |
| 6 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 88.37% | 0.00% | +88.37 pp |
| 6 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.61% | 0.00% | +90.61 pp |
| 6 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 91.81% | 0.00% | +91.81 pp |
| 6 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 56.16% | 0.00% | +56.16 pp |
| 6 | Client 1 | `Normal` | 21.87% | 18.89% | 81.16% | 0.00% | +81.16 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 90.35% | 0.00% | +90.35 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 95.55% | 0.00% | +95.55 pp |
| 6 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `Normal` | 19.34% | 34.17% | 80.41% | 0.00% | +80.41 pp |
| 6 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `DDoS_UDP` | 18.14% | 0.66% | 92.31% | 0.00% | +92.31 pp |
| 6 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 6 | Client 3 | `Ransomware` | 18.14% | 18.22% | 94.25% | 0.00% | +94.25 pp |
| 6 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 95.09% | 0.00% | +95.09 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 87.05% | 0.00% | +87.05 pp |
| 6 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 0.00% | +92.06 pp |
| 6 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 6 | Client 4 | `Password` | 22.89% | 15.81% | 68.09% | 0.00% | +68.09 pp |
| 6 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 58.89% | 0.00% | +58.89 pp |
| 6 | Client 4 | `XSS` | 22.89% | 16.67% | 60.50% | 0.00% | +60.50 pp |
| 7 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 78.68% | 0.00% | +78.68 pp |
| 7 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 96.21% | 0.00% | +96.21 pp |
| 7 | Client 1 | `DDoS_TCP` | 21.87% | 14.90% | 76.81% | 0.00% | +76.81 pp |
| 7 | Client 1 | `Normal` | 21.87% | 18.89% | 94.30% | 0.00% | +94.30 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 7 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 53.67% | 0.00% | +53.67 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `Normal` | 19.34% | 34.17% | 80.68% | 0.00% | +80.68 pp |
| 7 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 7 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 0.00% | +99.59 pp |
| 7 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 62.38% | 0.00% | +62.38 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 85.04% | 0.00% | +85.04 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.10% | +96.63 pp |
| 7 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 0.00% | +92.06 pp |
| 7 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 7 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 70.56% | 0.00% | +70.56 pp |
| 7 | Client 4 | `XSS` | 22.89% | 16.67% | 93.00% | 0.00% | +93.00 pp |
| 8 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `DDoS_UDP` | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `Normal` | 17.76% | 2.33% | 76.92% | 0.00% | +76.92 pp |
| 8 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 89.53% | 0.00% | +89.53 pp |
| 8 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 90.61% | 0.00% | +90.61 pp |
| 8 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 97.66% | 0.00% | +97.66 pp |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 56.16% | 0.00% | +56.16 pp |
| 8 | Client 1 | `Normal` | 21.87% | 18.89% | 94.41% | 0.00% | +94.41 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 96.35% | 0.00% | +96.35 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 88.61% | 0.00% | +88.61 pp |
| 8 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 2 | `DDoS_UDP` | 19.34% | 6.01% | 91.83% | 0.00% | +91.83 pp |
| 8 | Client 2 | `Normal` | 19.34% | 34.17% | 80.41% | 0.00% | +80.41 pp |
| 8 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 3 | `Normal` | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp |
| 8 | Client 3 | `Ransomware` | 18.14% | 18.22% | 54.93% | 0.00% | +54.93 pp |
| 8 | Client 3 | `SQL_injection` | 18.14% | 10.67% | 90.19% | 0.00% | +90.19 pp |
| 8 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 93.81% | 0.00% | +93.81 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.43% | 0.00% | +97.43 pp |
| 8 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `DDoS_UDP` | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `Normal` | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp |
| 8 | Client 4 | `XSS` | 22.89% | 16.67% | 98.93% | 0.00% | +98.93 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 76.92% | 0.00% | +76.92 pp | ⚠️ ALERT |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 92.05% | 93.87% | -1.82 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 89.53% | 0.00% | +89.53 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 13.22% | 0.00% | +13.22 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 90.61% | 0.00% | +90.61 pp | ⚠️ ALERT |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 0.00% | +97.66 pp | ⚠️ ALERT |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 56.16% | 0.00% | +56.16 pp | ⚠️ ALERT |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 0.00% | +94.41 pp | ⚠️ ALERT |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 96.35% | 0.00% | +96.35 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 0.00% | 93.87% | -93.87 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 88.61% | 0.00% | +88.61 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 91.83% | 0.00% | +91.83 pp | ⚠️ ALERT |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 80.41% | 0.00% | +80.41 pp | ⚠️ ALERT |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 41.78% | 0.00% | +41.78 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 0.00% | 93.87% | -93.87 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.08% | 0.00% | +82.08 pp | ⚠️ ALERT |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 54.93% | 0.00% | +54.93 pp | ⚠️ ALERT |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 90.19% | 0.00% | +90.19 pp | ⚠️ ALERT |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 0.00% | 93.87% | -93.87 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 93.81% | 0.00% | +93.81 pp | ⚠️ ALERT |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.43% | 0.00% | +97.43 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 3.97% | 0.00% | +3.97 pp | OK |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 0.00% | +83.16 pp | ⚠️ ALERT |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 12.39% | 0.00% | +12.39 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 0.00% | 93.87% | -93.87 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 47.78% | 0.00% | +47.78 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 98.93% | 0.00% | +98.93 pp | ⚠️ ALERT |

# 🔍 Local–Global Class Gap Diagnostic Report: `14_mod5_sec_3of5_fedmedian`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **171** (Vòng cuối `Round 8`: **17** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **50.21%** | 0.00% | **+50.21** |
| 8 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | **56.62%** | 0.00% | **+56.62** |
| 8 | Client 1 | `Normal` | 35.16% | 11.57% | **81.85%** | 0.00% | **+81.85** |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | **99.37%** | 0.00% | **+99.37** |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | **81.37%** | 0.00% | **+81.37** |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | **97.92%** | 0.00% | **+97.92** |
| 8 | Client 2 | `Normal` | 19.81% | 51.20% | **94.91%** | 0.00% | **+94.91** |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | **91.33%** | 0.00% | **+91.33** |
| 8 | Client 3 | `XSS` | 13.55% | 12.95% | **94.07%** | 0.00% | **+94.07** |
| 8 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `Normal` | 16.49% | 4.07% | **80.99%** | 0.00% | **+80.99** |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | **95.76%** | 0.00% | **+95.76** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 98.40% | 0.00% | +98.40 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.38% | 0.00% | +54.38 pp |
| 1 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 84.65% | 0.00% | +84.65 pp |
| 1 | Client 1 | `DDoS_ICMP` | 35.16% | 0.02% | 66.67% | 0.00% | +66.67 pp |
| 1 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 69.12% | 0.00% | +69.12 pp |
| 1 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 85.37% | 0.00% | +85.37 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 91.22% | 0.00% | +91.22 pp |
| 1 | Client 1 | `XSS` | 35.16% | 12.45% | 83.65% | 0.00% | +83.65 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 1 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Normal` | 13.55% | 3.81% | 96.49% | 0.00% | +96.49 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 91.33% | 0.00% | +91.33 pp |
| 1 | Client 3 | `XSS` | 13.55% | 12.95% | 99.74% | 0.00% | +99.74 pp |
| 1 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 1 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.54% | 19.32% | +72.22 pp |
| 2 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.42% | 0.00% | +97.42 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.31% | 0.00% | +98.31 pp |
| 2 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 53.80% | 0.00% | +53.80 pp |
| 2 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 2 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 2 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 95.87% | 0.00% | +95.87 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.97% | 0.00% | +88.97 pp |
| 2 | Client 1 | `XSS` | 35.16% | 12.45% | 83.17% | 0.00% | +83.17 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 0.00% | +82.46 pp |
| 2 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 17.49% | +79.88 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.97% | 0.00% | +92.97 pp |
| 2 | Client 3 | `XSS` | 13.55% | 12.95% | 94.07% | 0.00% | +94.07 pp |
| 2 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.87% | 17.49% | +82.38 pp |
| 3 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 98.72% | 0.00% | +98.72 pp |
| 3 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.49% | 0.00% | +97.49 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.23% | 0.00% | +98.23 pp |
| 3 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 52.97% | 0.00% | +52.97 pp |
| 3 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 3 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 3 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 94.47% | 0.00% | +94.47 pp |
| 3 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 89.40% | 0.00% | +89.40 pp |
| 3 | Client 1 | `XSS` | 35.16% | 12.45% | 72.43% | 0.00% | +72.43 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 3 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 0.00% | +82.46 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.04% | 0.00% | +92.04 pp |
| 3 | Client 3 | `XSS` | 13.55% | 12.95% | 99.48% | 0.00% | +99.48 pp |
| 3 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 4 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 94.23% | 0.00% | +94.23 pp |
| 4 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.05% | 0.00% | +98.05 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 96.33% | 0.00% | +96.33 pp |
| 4 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 4 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 4 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 81.18% | 0.00% | +81.18 pp |
| 4 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 89.61% | 0.00% | +89.61 pp |
| 4 | Client 1 | `XSS` | 35.16% | 12.45% | 85.84% | 0.00% | +85.84 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 4 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `Normal` | 13.55% | 3.81% | 83.33% | 0.00% | +83.33 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.27% | 0.00% | +92.27 pp |
| 4 | Client 3 | `XSS` | 13.55% | 12.95% | 94.07% | 0.00% | +94.07 pp |
| 4 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 95.45% | 0.00% | +95.45 pp |
| 4 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 5 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 94.55% | 0.00% | +94.55 pp |
| 5 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.98% | 0.00% | +97.98 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.41% | 0.00% | +51.41 pp |
| 5 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 69.64% | 0.00% | +69.64 pp |
| 5 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 5 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 5 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 86.35% | 0.00% | +86.35 pp |
| 5 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 86.62% | 0.00% | +86.62 pp |
| 5 | Client 1 | `XSS` | 35.16% | 12.45% | 72.81% | 0.00% | +72.81 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 88.89% | 0.00% | +88.89 pp |
| 5 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 5 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Normal` | 13.55% | 3.81% | 82.46% | 0.00% | +82.46 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 94.61% | 0.00% | +94.61 pp |
| 5 | Client 3 | `XSS` | 13.55% | 12.95% | 86.34% | 0.00% | +86.34 pp |
| 5 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 0.00% | +91.34 pp |
| 6 | Client 0 | `DDoS_ICMP` | 14.99% | 0.21% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 92.31% | 0.00% | +92.31 pp |
| 6 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.48% | +99.52 pp |
| 6 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 95.55% | 0.00% | +95.55 pp |
| 6 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 6 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 6 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 72.22% | 0.00% | +72.22 pp |
| 6 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.15% | 0.00% | +87.15 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 88.89% | 0.48% | +88.41 pp |
| 6 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 6 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `Normal` | 13.55% | 3.81% | 78.07% | 0.00% | +78.07 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 95.08% | 0.00% | +95.08 pp |
| 6 | Client 3 | `XSS` | 13.55% | 12.95% | 70.88% | 0.00% | +70.88 pp |
| 6 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.48% | +99.52 pp |
| 6 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 6 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.60% | 0.27% | +99.33 pp |
| 7 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 96.47% | 0.00% | +96.47 pp |
| 7 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 96.40% | 0.00% | +96.40 pp |
| 7 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 50.74% | 0.00% | +50.74 pp |
| 7 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 7 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 74.60% | 0.00% | +74.60 pp |
| 7 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 79.55% | 0.00% | +79.55 pp |
| 7 | Client 1 | `XSS` | 35.16% | 12.45% | 56.75% | 0.00% | +56.75 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.77% | 0.00% | +99.77 pp |
| 7 | Client 2 | `Normal` | 19.81% | 51.20% | 94.87% | 0.00% | +94.87 pp |
| 7 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 88.99% | 0.00% | +88.99 pp |
| 7 | Client 3 | `XSS` | 13.55% | 12.95% | 94.33% | 0.00% | +94.33 pp |
| 7 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `MITM` | 16.49% | 4.50% | 90.26% | 0.00% | +90.26 pp |
| 7 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 7 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 0.00% | +91.34 pp |
| 8 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 50.21% | 0.00% | +50.21 pp |
| 8 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 56.62% | 0.00% | +56.62 pp |
| 8 | Client 1 | `Normal` | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 99.37% | 0.00% | +99.37 pp |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 81.37% | 0.00% | +81.37 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 97.92% | 0.00% | +97.92 pp |
| 8 | Client 2 | `Normal` | 19.81% | 51.20% | 94.91% | 0.00% | +94.91 pp |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 3 | `DDoS_ICMP` | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 91.33% | 0.00% | +91.33 pp |
| 8 | Client 3 | `XSS` | 13.55% | 12.95% | 94.07% | 0.00% | +94.07 pp |
| 8 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `Normal` | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | 95.76% | 0.00% | +95.76 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 42.44% | 0.00% | +42.44 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 40.11% | -40.11 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 97.70% | 99.90% | -2.21 pp | OK |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 50.21% | 0.00% | +50.21 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 1.49% | 0.00% | +1.49 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 56.62% | 0.00% | +56.62 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 0.00% | +81.85 pp | ⚠️ ALERT |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 40.11% | -40.11 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 99.37% | 0.00% | +99.37 pp | ⚠️ ALERT |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 81.37% | 0.00% | +81.37 pp | ⚠️ ALERT |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 5.13% | 0.00% | +5.13 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 97.92% | 0.00% | +97.92 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 94.91% | 0.00% | +94.91 pp | ⚠️ ALERT |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 0.00% | 40.11% | -40.11 pp | OK |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 91.33% | 0.00% | +91.33 pp | ⚠️ ALERT |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 94.07% | 0.00% | +94.07 pp | ⚠️ ALERT |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 18.83% | 0.00% | +18.83 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 0.00% | +80.99 pp | ⚠️ ALERT |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 95.76% | 0.00% | +95.76 pp | ⚠️ ALERT |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 99.80% | 40.11% | +59.69 pp | OK |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 99.90% | -99.90 pp | OK |

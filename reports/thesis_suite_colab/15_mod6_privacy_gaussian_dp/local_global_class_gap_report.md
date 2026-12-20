# 🔍 Local–Global Class Gap Diagnostic Report: `15_mod6_privacy_gaussian_dp`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **125** (Vòng cuối `Round 8`: **8** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | **97.37%** | 18.18% | **+79.19** |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | **83.56%** | 15.00% | **+68.56** |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | **73.08%** | 15.00% | **+58.08** |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | **50.00%** | 0.00% | **+50.00** |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | **97.26%** | 0.00% | **+97.26** |
| 8 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | **82.61%** | 15.00% | **+67.61** |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | **99.21%** | 18.18% | **+81.02** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_ICMP` | 17.76% | 5.76% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `DDoS_TCP` | 17.76% | 10.75% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `MITM` | 17.76% | 0.98% | 89.47% | 0.00% | +89.47 pp |
| 1 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 0.00% | +50.99 pp |
| 1 | Client 0 | `Uploading` | 17.76% | 24.02% | 90.56% | 0.00% | +90.56 pp |
| 1 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 87.60% | 0.00% | +87.60 pp |
| 1 | Client 0 | `XSS` | 17.76% | 7.52% | 70.51% | 0.00% | +70.51 pp |
| 1 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 91.10% | 0.00% | +91.10 pp |
| 1 | Client 1 | `DDoS_ICMP` | 21.87% | 3.53% | 94.74% | 0.00% | +94.74 pp |
| 1 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 6.00% | +73.45 pp |
| 1 | Client 1 | `Password` | 21.87% | 6.24% | 62.25% | 0.00% | +62.25 pp |
| 1 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 89.96% | 0.00% | +89.96 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 71.60% | 0.00% | +71.60 pp |
| 1 | Client 2 | `DDoS_ICMP` | 19.34% | 3.45% | 96.60% | 0.00% | +96.60 pp |
| 1 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 6.00% | +67.08 pp |
| 1 | Client 2 | `Ransomware` | 19.34% | 11.82% | 58.81% | 0.00% | +58.81 pp |
| 1 | Client 2 | `Vulnerability_scanner` | 19.34% | 0.44% | 63.16% | 0.00% | +63.16 pp |
| 1 | Client 3 | `DDoS_ICMP` | 18.14% | 32.62% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.40% | 0.00% | +97.40 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 92.66% | 0.00% | +92.66 pp |
| 1 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.73% | 0.00% | +96.73 pp |
| 1 | Client 4 | `DDoS_ICMP` | 22.89% | 2.40% | 98.35% | 0.00% | +98.35 pp |
| 1 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 69.57% | 6.00% | +63.57 pp |
| 1 | Client 4 | `MITM` | 22.89% | 2.49% | 92.06% | 0.00% | +92.06 pp |
| 1 | Client 4 | `Password` | 22.89% | 15.81% | 86.61% | 0.00% | +86.61 pp |
| 1 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 82.78% | 0.00% | +82.78 pp |
| 1 | Client 4 | `XSS` | 22.89% | 16.67% | 74.38% | 0.00% | +74.38 pp |
| 2 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 0.00% | +92.11 pp |
| 2 | Client 0 | `Ransomware` | 17.76% | 3.84% | 50.99% | 0.00% | +50.99 pp |
| 2 | Client 0 | `Uploading` | 17.76% | 24.02% | 94.17% | 0.00% | +94.17 pp |
| 2 | Client 0 | `Vulnerability_scanner` | 17.76% | 6.58% | 87.60% | 0.00% | +87.60 pp |
| 2 | Client 0 | `XSS` | 17.76% | 7.52% | 53.56% | 7.26% | +46.30 pp |
| 2 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 91.76% | 0.00% | +91.76 pp |
| 2 | Client 1 | `Password` | 21.87% | 6.24% | 55.96% | 0.00% | +55.96 pp |
| 2 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 21.87% | 5.35% | 90.73% | 0.00% | +90.73 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 80.37% | 0.00% | +80.37 pp |
| 2 | Client 2 | `Ransomware` | 19.34% | 11.82% | 63.96% | 0.00% | +63.96 pp |
| 2 | Client 2 | `Vulnerability_scanner` | 19.34% | 0.44% | 57.89% | 0.00% | +57.89 pp |
| 2 | Client 2 | `XSS` | 19.34% | 4.74% | 55.45% | 7.26% | +48.18 pp |
| 2 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.12% | 0.00% | +97.12 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 18.14% | 17.34% | 91.37% | 0.00% | +91.37 pp |
| 2 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 2 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 0.00% | +99.21 pp |
| 2 | Client 4 | `Password` | 22.89% | 15.81% | 70.59% | 0.00% | +70.59 pp |
| 2 | Client 4 | `Uploading` | 22.89% | 7.11% | 65.56% | 0.00% | +65.56 pp |
| 2 | Client 4 | `Vulnerability_scanner` | 22.89% | 3.56% | 81.11% | 0.00% | +81.11 pp |
| 2 | Client 4 | `XSS` | 22.89% | 16.67% | 81.97% | 7.26% | +74.71 pp |
| 3 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 11.57% | +80.53 pp |
| 3 | Client 0 | `Uploading` | 17.76% | 24.02% | 92.68% | 13.34% | +79.34 pp |
| 3 | Client 0 | `XSS` | 17.76% | 7.52% | 52.54% | 14.63% | +37.92 pp |
| 3 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 89.62% | 0.00% | +89.62 pp |
| 3 | Client 1 | `Password` | 21.87% | 6.24% | 74.50% | 0.00% | +74.50 pp |
| 3 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 4.67% | +95.33 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 92.02% | 0.00% | +92.02 pp |
| 3 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 4.67% | +53.02 pp |
| 3 | Client 2 | `Ransomware` | 19.34% | 11.82% | 98.02% | 6.41% | +91.61 pp |
| 3 | Client 2 | `XSS` | 19.34% | 4.74% | 54.46% | 14.63% | +39.83 pp |
| 3 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.18% | 6.41% | +92.77 pp |
| 3 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 3 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 11.57% | +87.64 pp |
| 3 | Client 4 | `Password` | 22.89% | 15.81% | 81.35% | 0.00% | +81.35 pp |
| 3 | Client 4 | `Uploading` | 22.89% | 7.11% | 59.72% | 13.34% | +46.38 pp |
| 3 | Client 4 | `XSS` | 22.89% | 16.67% | 76.39% | 14.63% | +61.77 pp |
| 4 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 14.88% | +85.12 pp |
| 4 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 11.36% | +40.30 pp |
| 4 | Client 0 | `Uploading` | 17.76% | 24.02% | 90.14% | 17.53% | +72.61 pp |
| 4 | Client 0 | `XSS` | 17.76% | 7.52% | 62.71% | 14.83% | +47.89 pp |
| 4 | Client 1 | `DDoS_HTTP` | 21.87% | 12.56% | 87.48% | 7.39% | +80.09 pp |
| 4 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 16.00% | +63.45 pp |
| 4 | Client 1 | `Password` | 21.87% | 6.24% | 91.39% | 0.00% | +91.39 pp |
| 4 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.34% | 17.88% | 86.13% | 7.39% | +78.74 pp |
| 4 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 16.00% | +57.08 pp |
| 4 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 4 | Client 2 | `Ransomware` | 19.34% | 11.82% | 63.17% | 11.36% | +51.81 pp |
| 4 | Client 2 | `XSS` | 19.34% | 4.74% | 72.77% | 14.83% | +57.95 pp |
| 4 | Client 3 | `Ransomware` | 18.14% | 18.22% | 97.12% | 11.36% | +85.77 pp |
| 4 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.81% | 0.00% | +96.81 pp |
| 4 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 69.57% | 16.00% | +53.57 pp |
| 4 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.88% | +84.33 pp |
| 4 | Client 4 | `Password` | 22.89% | 15.81% | 77.47% | 0.00% | +77.47 pp |
| 4 | Client 4 | `XSS` | 22.89% | 16.67% | 82.44% | 14.83% | +67.62 pp |
| 5 | Client 0 | `MITM` | 17.76% | 0.98% | 100.00% | 14.88% | +85.12 pp |
| 5 | Client 0 | `Ransomware` | 17.76% | 3.84% | 51.66% | 17.86% | +33.80 pp |
| 5 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 2.00% | +77.45 pp |
| 5 | Client 1 | `Password` | 21.87% | 6.24% | 70.53% | 2.80% | +67.73 pp |
| 5 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 5 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 2.00% | +71.08 pp |
| 5 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 50.00% | 0.00% | +50.00 pp |
| 5 | Client 2 | `Ransomware` | 19.34% | 11.82% | 98.22% | 17.86% | +80.36 pp |
| 5 | Client 3 | `Ransomware` | 18.14% | 18.22% | 99.59% | 17.86% | +81.73 pp |
| 5 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.46% | 0.00% | +96.46 pp |
| 5 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 2.00% | +80.61 pp |
| 5 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.88% | +84.33 pp |
| 5 | Client 4 | `Password` | 22.89% | 15.81% | 82.85% | 2.80% | +80.05 pp |
| 6 | Client 0 | `MITM` | 17.76% | 0.98% | 97.37% | 14.88% | +82.49 pp |
| 6 | Client 0 | `Ransomware` | 17.76% | 3.84% | 52.98% | 18.22% | +34.76 pp |
| 6 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 79.45% | 2.00% | +77.45 pp |
| 6 | Client 1 | `Password` | 21.87% | 6.24% | 77.15% | 19.22% | +57.93 pp |
| 6 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 57.59% | 0.00% | +57.59 pp |
| 6 | Client 2 | `Backdoor` | 19.34% | 5.19% | 91.89% | 0.00% | +91.89 pp |
| 6 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 2.00% | +71.08 pp |
| 6 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 57.69% | 0.00% | +57.69 pp |
| 6 | Client 3 | `Ransomware` | 18.14% | 18.22% | 98.08% | 18.22% | +79.86 pp |
| 6 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 6 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 56.52% | 2.00% | +54.52 pp |
| 6 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 14.88% | +84.33 pp |
| 6 | Client 4 | `Password` | 22.89% | 15.81% | 78.22% | 19.22% | +59.00 pp |
| 7 | Client 0 | `MITM` | 17.76% | 0.98% | 92.11% | 17.36% | +74.75 pp |
| 7 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 82.19% | 14.00% | +68.19 pp |
| 7 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Fingerprinting` | 18.14% | 0.42% | 70.59% | 14.00% | +56.59 pp |
| 7 | Client 4 | `Backdoor` | 22.89% | 22.34% | 96.90% | 0.00% | +96.90 pp |
| 7 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 78.26% | 14.00% | +64.26 pp |
| 7 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 17.36% | +81.85 pp |
| 8 | Client 0 | `MITM` | 17.76% | 0.98% | 97.37% | 18.18% | +79.19 pp |
| 8 | Client 1 | `Fingerprinting` | 21.87% | 1.52% | 83.56% | 15.00% | +68.56 pp |
| 8 | Client 1 | `Port_Scanning` | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 2 | `Fingerprinting` | 19.34% | 0.61% | 73.08% | 15.00% | +58.08 pp |
| 8 | Client 2 | `Port_Scanning` | 19.34% | 0.60% | 50.00% | 0.00% | +50.00 pp |
| 8 | Client 4 | `Backdoor` | 22.89% | 22.34% | 97.26% | 0.00% | +97.26 pp |
| 8 | Client 4 | `Fingerprinting` | 22.89% | 0.46% | 82.61% | 15.00% | +67.61 pp |
| 8 | Client 4 | `MITM` | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 44 | 17.76% | 1.13% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `DDoS_HTTP` | 1 | 17.76% | 0.03% | 0.00% | 62.03% | -62.03 pp | OK |
| Client 0 | `DDoS_ICMP` | 226 | 17.76% | 5.76% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 422 | 17.76% | 10.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 947 | 17.76% | 24.13% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 1 | 17.76% | 0.02% | 0.00% | 15.00% | -15.00 pp | OK |
| Client 0 | `MITM` | 38 | 17.76% | 0.98% | 97.37% | 18.18% | +79.19 pp | ⚠️ ALERT |
| Client 0 | `Normal` | 91 | 17.76% | 2.33% | 80.22% | 94.77% | -14.55 pp | OK |
| Client 0 | `Password` | 201 | 17.76% | 5.12% | 46.27% | 27.53% | +18.74 pp | OK |
| Client 0 | `Port_Scanning` | 2 | 17.76% | 0.05% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Ransomware` | 151 | 17.76% | 3.84% | 52.98% | 20.15% | +32.83 pp | OK |
| Client 0 | `SQL_injection` | 305 | 17.76% | 7.76% | 73.11% | 90.20% | -17.09 pp | OK |
| Client 0 | `Uploading` | 943 | 17.76% | 24.02% | 84.73% | 38.36% | +46.37 pp | OK |
| Client 0 | `Vulnerability_scanner` | 258 | 17.76% | 6.58% | 88.76% | 87.30% | +1.46 pp | OK |
| Client 0 | `XSS` | 295 | 17.76% | 7.52% | 73.22% | 65.37% | +7.85 pp | OK |
| Client 1 | `Backdoor` | 30 | 21.87% | 0.62% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `DDoS_HTTP` | 607 | 21.87% | 12.56% | 89.95% | 62.03% | +27.92 pp | OK |
| Client 1 | `DDoS_ICMP` | 171 | 21.87% | 3.53% | 97.66% | 100.00% | -2.34 pp | OK |
| Client 1 | `DDoS_TCP` | 720 | 21.87% | 14.90% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 45 | 21.87% | 0.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 73 | 21.87% | 1.52% | 83.56% | 15.00% | +68.56 pp | ⚠️ ALERT |
| Client 1 | `MITM` | 4 | 21.87% | 0.08% | 0.00% | 18.18% | -18.18 pp | OK |
| Client 1 | `Normal` | 913 | 21.87% | 18.89% | 94.41% | 94.77% | -0.36 pp | OK |
| Client 1 | `Password` | 302 | 21.87% | 6.24% | 77.48% | 27.53% | +49.96 pp | OK |
| Client 1 | `Port_Scanning` | 1370 | 21.87% | 28.37% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 1 | `Ransomware` | 144 | 21.87% | 2.97% | 7.64% | 20.15% | -12.51 pp | OK |
| Client 1 | `SQL_injection` | 68 | 21.87% | 1.41% | 63.24% | 90.20% | -26.97 pp | OK |
| Client 1 | `Uploading` | 75 | 21.87% | 1.55% | 46.67% | 38.36% | +8.30 pp | OK |
| Client 1 | `Vulnerability_scanner` | 259 | 21.87% | 5.35% | 87.26% | 87.30% | -0.04 pp | OK |
| Client 1 | `XSS` | 51 | 21.87% | 1.06% | 47.06% | 65.37% | -18.31 pp | OK |
| Client 2 | `Backdoor` | 222 | 19.34% | 5.19% | 1.80% | 0.00% | +1.80 pp | OK |
| Client 2 | `DDoS_HTTP` | 764 | 19.34% | 17.88% | 83.51% | 62.03% | +21.48 pp | OK |
| Client 2 | `DDoS_ICMP` | 147 | 19.34% | 3.45% | 97.28% | 100.00% | -2.72 pp | OK |
| Client 2 | `DDoS_TCP` | 91 | 19.34% | 2.13% | 47.25% | 100.00% | -52.75 pp | OK |
| Client 2 | `DDoS_UDP` | 257 | 19.34% | 6.01% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 26 | 19.34% | 0.61% | 73.08% | 15.00% | +58.08 pp | ⚠️ ALERT |
| Client 2 | `Normal` | 1460 | 19.34% | 34.17% | 93.49% | 94.77% | -1.28 pp | OK |
| Client 2 | `Password` | 63 | 19.34% | 1.47% | 28.57% | 27.53% | +1.04 pp | OK |
| Client 2 | `Port_Scanning` | 26 | 19.34% | 0.60% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 2 | `Ransomware` | 505 | 19.34% | 11.82% | 96.83% | 20.15% | +76.69 pp | OK |
| Client 2 | `SQL_injection` | 436 | 19.34% | 10.21% | 88.76% | 90.20% | -1.44 pp | OK |
| Client 2 | `Uploading` | 55 | 19.34% | 1.29% | 47.27% | 38.36% | +8.91 pp | OK |
| Client 2 | `Vulnerability_scanner` | 19 | 19.34% | 0.44% | 63.16% | 87.30% | -24.14 pp | OK |
| Client 2 | `XSS` | 202 | 19.34% | 4.74% | 69.31% | 65.37% | +3.93 pp | OK |
| Client 3 | `Backdoor` | 2 | 18.14% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_HTTP` | 91 | 18.14% | 2.28% | 21.98% | 62.03% | -40.05 pp | OK |
| Client 3 | `DDoS_ICMP` | 1307 | 18.14% | 32.62% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 202 | 18.14% | 5.03% | 39.11% | 100.00% | -60.89 pp | OK |
| Client 3 | `DDoS_UDP` | 26 | 18.14% | 0.66% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 17 | 18.14% | 0.42% | 23.53% | 15.00% | +8.53 pp | OK |
| Client 3 | `MITM` | 2 | 18.14% | 0.05% | 0.00% | 18.18% | -18.18 pp | OK |
| Client 3 | `Normal` | 452 | 18.14% | 11.27% | 82.30% | 94.77% | -12.47 pp | OK |
| Client 3 | `Password` | 34 | 18.14% | 0.84% | 20.59% | 27.53% | -6.94 pp | OK |
| Client 3 | `Port_Scanning` | 1 | 18.14% | 0.03% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Ransomware` | 730 | 18.14% | 18.22% | 99.18% | 20.15% | +79.03 pp | OK |
| Client 3 | `SQL_injection` | 428 | 18.14% | 10.67% | 100.00% | 90.20% | +9.80 pp | OK |
| Client 3 | `Uploading` | 6 | 18.14% | 0.14% | 16.67% | 38.36% | -21.70 pp | OK |
| Client 3 | `Vulnerability_scanner` | 695 | 18.14% | 17.34% | 92.09% | 87.30% | +4.78 pp | OK |
| Client 3 | `XSS` | 15 | 18.14% | 0.38% | 20.00% | 65.37% | -45.37 pp | OK |
| Client 4 | `Backdoor` | 1130 | 22.89% | 22.34% | 97.26% | 0.00% | +97.26 pp | ⚠️ ALERT |
| Client 4 | `DDoS_HTTP` | 16 | 22.89% | 0.31% | 12.50% | 62.03% | -49.53 pp | OK |
| Client 4 | `DDoS_ICMP` | 121 | 22.89% | 2.40% | 97.52% | 100.00% | -2.48 pp | OK |
| Client 4 | `DDoS_UDP` | 755 | 22.89% | 14.92% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 23 | 22.89% | 0.46% | 82.61% | 15.00% | +67.61 pp | ⚠️ ALERT |
| Client 4 | `MITM` | 126 | 22.89% | 2.49% | 99.21% | 18.18% | +81.02 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 487 | 22.89% | 9.62% | 83.16% | 94.77% | -11.61 pp | OK |
| Client 4 | `Password` | 799 | 22.89% | 15.81% | 74.34% | 27.53% | +46.82 pp | OK |
| Client 4 | `Port_Scanning` | 10 | 22.89% | 0.20% | 40.00% | 0.00% | +40.00 pp | OK |
| Client 4 | `SQL_injection` | 207 | 22.89% | 4.10% | 70.53% | 90.20% | -19.67 pp | OK |
| Client 4 | `Uploading` | 360 | 22.89% | 7.11% | 58.61% | 38.36% | +20.25 pp | OK |
| Client 4 | `Vulnerability_scanner` | 180 | 22.89% | 3.56% | 82.22% | 87.30% | -5.08 pp | OK |
| Client 4 | `XSS` | 843 | 22.89% | 16.67% | 84.58% | 65.37% | +19.21 pp | OK |

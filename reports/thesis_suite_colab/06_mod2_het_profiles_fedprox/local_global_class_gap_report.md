# 🔍 Local–Global Class Gap Diagnostic Report: `06_mod2_het_profiles_fedprox`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **50** (Vòng cuối `Round 8`: **6** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | **57.56%** | 0.00% | **+57.56** |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **98.53%** | 0.00% | **+98.53** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **52.90%** | 0.59% | **+52.31** |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **93.42%** | 8.88% | **+84.54** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.67%** | 8.88% | **+82.79** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.28% | 0.00% | +97.28 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.20% | 0.00% | +51.20 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 71.87% | 17.07% | +54.80 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.53% | 0.18% | +99.35 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.42% | 0.00% | +97.42 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.47% | 6.08% | +46.39 pp |
| 2 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 82.51% | 16.29% | +66.21 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 90.26% | 10.74% | +79.52 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.21% | 0.00% | +91.21 pp |
| 3 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 96.96% | 5.69% | +91.28 pp |
| 3 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 51.32% | 2.38% | +48.93 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.80% | 2.38% | +97.42 pp |
| 4 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.39% | 0.00% | +98.39 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.61% | 5.69% | +46.93 pp |
| 4 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 2.66% | +94.71 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.80% | 2.66% | +97.14 pp |
| 5 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.19% | 0.00% | +98.19 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.98% | 4.22% | +47.76 pp |
| 5 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 6.32% | +89.73 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 6.32% | +93.61 pp |
| 6 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.84% | 0.00% | +97.84 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.75% | 2.06% | +50.70 pp |
| 6 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 11.63% | +87.05 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.80% | 11.63% | +88.17 pp |
| 7 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.93% | 0.00% | +99.93 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.88% | 3.73% | +94.16 pp |
| 7 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 5.77% | +92.92 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.87% | 5.77% | +94.10 pp |
| 8 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.53% | 0.00% | +98.53 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.90% | 0.59% | +52.31 pp |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 93.42% | 8.88% | +84.54 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 8.88% | +82.79 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 93.83% | +6.17 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 98.72% | 100.00% | -1.28 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 0.00% | 90.91% | -90.91 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 13.79% | 31.23% | -17.44 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp | ⚠️ ALERT |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 8.88% | -8.88 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 98.53% | 0.00% | +98.53 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 91.34% | -91.34 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 52.90% | 0.59% | +52.31 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 42.41% | 84.85% | -42.44 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 93.83% | +6.17 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 68.38% | 71.00% | -2.62 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.81% | -12.97 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 26.73% | 31.23% | -4.50 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 8.88% | -8.88 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 98.67% | 62.85% | +35.82 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 86.83% | 83.93% | +2.90 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 81.18% | 91.34% | -10.16 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.65% | 84.85% | +14.80 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 93.83% | -93.83 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 71.00% | +29.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 94.87% | 94.81% | +0.05 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 62.85% | -62.85 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 47.92% | 91.34% | -43.43 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 50.00% | 84.85% | -34.85 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 93.83% | +6.17 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 71.00% | -71.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 83.33% | 94.81% | -11.48 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 93.42% | 8.88% | +84.54 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 95.78% | 83.93% | +11.86 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 98.97% | 91.34% | +7.63 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 0.59% | -0.59 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 94.81% | 90.91% | +3.90 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.81% | -13.83 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 31.23% | +68.77 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.67% | 8.88% | +82.79 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 0.00% | 62.85% | -62.85 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 0.00% | +0.00 pp | OK |

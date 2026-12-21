# 🔍 Local–Global Class Gap Diagnostic Report: `09_mod4_straggler_deadline_drop`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **64** (Vòng cuối `Round 8`: **6** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | **57.56%** | 16.98% | **+40.58** |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **99.02%** | 0.00% | **+99.02** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **54.59%** | 5.29% | **+49.30** |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | **100.00%** | 16.98% | **+83.02** |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | **92.86%** | 0.00% | **+92.86** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.67%** | 0.00% | **+91.67** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 0.97% | +99.03 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.28% | 0.00% | +97.28 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 96.12% | 5.10% | +91.02 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 86.07% | 2.23% | +83.84 pp |
| 1 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 0.97% | +99.03 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 0.00% | +94.74 pp |
| 1 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 0.97% | +99.03 pp |
| 1 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.34% | 0.00% | +91.34 pp |
| 2 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 3.45% | +96.55 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.10% | +57.46 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.26% | 0.00% | +98.26 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.88% | 6.47% | +91.41 pp |
| 2 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 3.45% | +96.55 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.10% | +99.90 pp |
| 2 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 0.00% | +94.74 pp |
| 2 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 3.45% | +96.55 pp |
| 2 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 9.51% | +90.49 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.80% | 0.00% | +99.80 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.44% | 0.00% | +99.44 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.11% | 6.08% | +47.03 pp |
| 3 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 3 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 10.01% | +89.99 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.39% | 0.00% | +98.39 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.48% | 6.67% | +44.82 pp |
| 4 | Client 1 | `Password` | 35.16% | 2.81% | 57.60% | 11.01% | +46.59 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 4 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 11.01% | +88.99 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.16% | 0.00% | +99.16 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.38% | 4.02% | +50.36 pp |
| 5 | Client 1 | `Password` | 35.16% | 2.81% | 53.92% | 10.11% | +43.81 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 10.11% | +89.89 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 6 | Client 0 | `MITM` | 14.99% | 0.19% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 15.59% | +39.53 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.81% | 0.00% | +98.81 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.52% | 3.63% | +50.89 pp |
| 6 | Client 1 | `Password` | 35.16% | 2.81% | 63.59% | 11.01% | +52.58 pp |
| 6 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 15.59% | +84.41 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 6 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 11.01% | +88.99 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.16% | 0.00% | +99.16 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.73% | 4.80% | +49.93 pp |
| 7 | Client 1 | `Password` | 35.16% | 2.81% | 62.67% | 12.21% | +50.46 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 69.74% | 0.00% | +69.74 pp |
| 7 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 12.21% | +87.79 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 8 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 16.98% | +40.58 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.02% | 0.00% | +99.02 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.59% | 5.29% | +49.30 pp |
| 8 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 16.98% | +83.02 pp |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 16.67% | 0.00% | +16.67 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 13.79% | 25.53% | -11.73 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 16.98% | +40.58 pp | ⚠️ ALERT |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.02% | 0.00% | +99.02 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 91.94% | -91.94 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 54.59% | 5.29% | +49.30 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 84.65% | 90.06% | -5.40 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 80.15% | 94.00% | -13.85 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.86% | -13.01 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 67.74% | 25.53% | +42.22 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 87.75% | 70.71% | +17.05 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 91.86% | 88.59% | +3.27 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 83.36% | 91.94% | -8.58 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.65% | 90.06% | +9.60 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 97.59% | -97.59 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 94.00% | +6.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 99.96% | 94.86% | +5.10 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 16.98% | +83.02 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 70.71% | -70.71 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 60.42% | 91.94% | -31.52 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 90.06% | -90.06 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 94.00% | -94.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 96.49% | 94.86% | +1.64 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 47.37% | 0.00% | +47.37 pp | OK |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 96.02% | 88.59% | +7.43 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.74% | 91.94% | +7.80 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 5.29% | -5.29 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.86% | -13.87 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 25.53% | +74.47 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 60.00% | 70.71% | -10.71 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 0.00% | +0.00 pp | OK |

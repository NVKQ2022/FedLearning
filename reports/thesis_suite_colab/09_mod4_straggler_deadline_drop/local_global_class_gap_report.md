# 🔍 Local–Global Class Gap Diagnostic Report: `09_mod4_straggler_deadline_drop`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **49** (Vòng cuối `Round 8`: **5** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **98.60%** | 0.00% | **+98.60** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **98.73%** | 4.02% | **+94.71** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **97.37%** | 0.00% | **+97.37** |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.54%** | 0.00% | **+91.54** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 14.99% | 0.19% | 83.33% | 0.00% | +83.33 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 4.17% | +50.95 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.28% | 0.00% | +97.28 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.88% | 4.02% | +49.86 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 4.17% | +95.83 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.53% | 0.00% | +99.53 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.81% | 0.00% | +98.81 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.10% | 6.08% | +48.02 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 2 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 7.81% | +92.19 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.47% | 0.00% | +91.47 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.09% | 0.00% | +99.09 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.59% | 6.27% | +92.31 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 3 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.10% | +99.90 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.21% | 0.00% | +97.21 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.73% | 6.96% | +47.77 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.20% | +99.80 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 5 | Client 0 | `MITM` | 14.99% | 0.19% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.30% | 0.00% | +99.30 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.60% | 7.06% | +90.54 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 69.74% | 0.00% | +69.74 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 2.30% | +97.70 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 6 | Client 0 | `MITM` | 14.99% | 0.19% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.30% | 0.00% | +99.30 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.53% | 4.02% | +49.51 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 68.42% | 0.00% | +68.42 pp |
| 6 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 13.51% | +86.49 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.53% | 0.00% | +98.53 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.11% | 4.41% | +48.70 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.80% | 0.00% | +99.80 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.60% | 0.00% | +98.60 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.73% | 4.02% | +94.71 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.54% | 0.00% | +91.54 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 95.88% | +4.12 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 41.38% | 23.22% | +18.16 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 32.17% | +25.39 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 98.60% | 0.00% | +98.60 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 91.94% | -91.94 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 98.73% | 4.02% | +94.71 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 79.21% | 89.02% | -9.81 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 95.88% | +4.12 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 39.31% | 100.00% | -60.69 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 79.41% | 94.00% | -14.59 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.81% | -12.97 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 67.28% | 23.22% | +44.06 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 90.90% | 73.33% | +17.58 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 91.33% | 85.81% | +5.51 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 83.46% | 91.94% | -8.48 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.65% | 89.02% | +10.64 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 95.88% | -95.88 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 94.00% | +6.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 99.96% | 94.81% | +5.14 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 32.17% | +67.83 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 73.33% | -73.33 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 64.58% | 91.94% | -27.36 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 50.00% | 89.02% | -39.02 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 95.88% | +4.12 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 94.00% | -94.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 83.33% | 94.81% | -11.48 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 97.42% | 85.81% | +11.61 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 93.81% | 91.94% | +1.87 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 4.02% | -4.02 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.81% | -13.83 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 23.22% | +76.78 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.54% | 0.00% | +91.54 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 30.00% | 73.33% | -43.33 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 0.00% | +0.00 pp | OK |

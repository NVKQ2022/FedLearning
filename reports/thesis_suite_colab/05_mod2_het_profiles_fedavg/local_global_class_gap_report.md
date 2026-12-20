# 🔍 Local–Global Class Gap Diagnostic Report: `05_mod2_het_profiles_fedavg`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **47** (Vòng cuối `Round 8`: **4** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **99.93%** | 0.19% | **+99.74** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **52.68%** | 3.92% | **+48.76** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **97.37%** | 0.00% | **+97.37** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **99.93%** | 0.00% | **+99.93** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 14.99% | 0.19% | 83.33% | 0.00% | +83.33 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 0.00% | +55.12 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.14% | 0.00% | +97.14 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 96.61% | 3.14% | +93.47 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 69.12% | 0.00% | +69.12 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Ransomware` | 13.55% | 2.54% | 93.42% | 0.00% | +93.42 pp |
| 1 | Client 4 | `MITM` | 16.49% | 4.50% | 92.86% | 0.00% | +92.86 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.54% | 0.00% | +91.54 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.07% | 0.00% | +57.07 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.21% | 0.00% | +97.21 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.16% | 3.04% | +95.12 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Ransomware` | 13.55% | 2.54% | 65.79% | 4.76% | +61.03 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 13.22% | +86.78 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.54% | 4.76% | +86.78 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.86% | 0.00% | +99.86 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.74% | 5.98% | +91.76 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 67.11% | 0.00% | +67.11 pp |
| 3 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 13.22% | +86.78 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.79% | 0.00% | +99.79 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.20% | 4.22% | +46.98 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 13.22% | +86.78 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 5 | Client 0 | `MITM` | 14.99% | 0.19% | 100.00% | 13.22% | +86.78 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.44% | 0.00% | +99.44 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.17% | 4.02% | +50.15 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 13.22% | +86.78 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.52% | 4.12% | +50.40 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 0.00% | +96.05 pp |
| 6 | Client 4 | `MITM` | 16.49% | 4.50% | 93.51% | 13.22% | +80.28 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.23% | 0.00% | +99.23 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 99.51% | 4.12% | +95.39 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 0.00% | +98.68 pp |
| 7 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 17.36% | +82.64 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.93% | 0.19% | +99.74 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.68% | 3.92% | +48.76 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 0.00% | +99.93 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 98.23% | +1.77 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 0.00% | 14.88% | -14.88 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 41.38% | 60.96% | -19.58 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 44.39% | +13.17 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.93% | 0.19% | +99.74 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 89.65% | -89.65 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 52.68% | 3.92% | +48.76 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 86.80% | 84.47% | +2.33 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 98.23% | +1.77 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 92.65% | 94.00% | -1.35 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 99.84% | -17.99 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 64.06% | 60.96% | +3.09 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 87.89% | 78.37% | +9.52 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 91.76% | 86.71% | +5.05 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 83.36% | 89.65% | -6.29 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.65% | 84.47% | +15.18 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 100.00% | 98.23% | +1.77 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 94.00% | +6.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 95.00% | 99.84% | -4.83 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 44.39% | +55.61 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 78.37% | -78.37 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 43.75% | 89.65% | -45.90 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 84.47% | -84.47 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 98.23% | +1.77 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 94.00% | -94.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 83.33% | 99.84% | -16.50 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 96.49% | 86.71% | +9.78 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.74% | 89.65% | +10.09 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 3.92% | -3.92 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 25.97% | 14.88% | +11.10 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 99.84% | -18.85 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 60.96% | +39.04 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 99.93% | 0.00% | +99.93 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 50.00% | 78.37% | -28.37 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 0.19% | -0.19 pp | OK |

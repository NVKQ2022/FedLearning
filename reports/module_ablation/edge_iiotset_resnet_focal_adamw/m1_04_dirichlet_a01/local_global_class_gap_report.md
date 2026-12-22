# 🔍 Local–Global Class Gap Diagnostic Report: `m1_04_dirichlet_a01`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **49** (Vòng cuối `Round 8`: **5** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **99.72%** | 0.00% | **+99.72** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **54.45%** | 3.82% | **+50.63** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **52.63%** | 0.00% | **+52.63** |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | **100.00%** | 19.01% | **+80.99** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.67%** | 0.00% | **+91.67** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 14.99% | 0.19% | 83.33% | 0.00% | +83.33 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 0.00% | +55.12 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.26% | 0.00% | +98.26 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.67% | 0.00% | +53.67 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 10.00% | +58.38 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 89.43% | 12.51% | +76.92 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 10.00% | +40.00 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 8.61% | +90.08 pp |
| 1 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 16.92% | +83.08 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.54% | 8.61% | +82.93 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.49% | 0.00% | +97.49 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.33% | 2.94% | +49.39 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 7.51% | +91.18 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 7.51% | +84.16 pp |
| 3 | Client 0 | `MITM` | 14.99% | 0.19% | 83.33% | 1.65% | +81.68 pp |
| 3 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 55.12% | 10.13% | +44.99 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.33% | 0.00% | +98.33 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.52% | 4.02% | +50.50 pp |
| 3 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 10.13% | +89.87 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 67.11% | 6.04% | +61.06 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 6.04% | +93.89 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.16% | 0.00% | +99.16 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 99.08% | 4.02% | +95.06 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 6.04% | +92.64 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 4.13% | +95.87 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 6.04% | +85.63 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.51% | 0.00% | +99.51 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 51.41% | 4.02% | +47.39 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 17.36% | +82.64 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.72% | 0.00% | +99.72 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.45% | 4.02% | +50.43 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 6 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 19.01% | +80.99 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.51% | 0.00% | +99.51 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 97.81% | 4.02% | +93.79 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 0.00% | +96.05 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 0.00% | +99.93 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.72% | 0.00% | +99.72 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.45% | 3.82% | +50.63 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 52.63% | 0.00% | +52.63 pp |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 19.01% | +80.99 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 99.08% | +0.92 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 16.67% | 19.01% | -2.34 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 44.83% | 49.85% | -5.02 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 44.29% | +13.27 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.72% | 0.00% | +99.72 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 90.15% | -90.15 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 54.45% | 3.82% | +50.63 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 83.66% | 85.61% | -1.94 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 99.08% | +0.92 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 78.68% | 94.00% | -15.32 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.98% | -13.13 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 64.52% | 49.85% | +14.67 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 88.52% | 77.59% | +10.93 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 92.18% | 85.71% | +6.47 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 83.36% | 90.15% | -6.78 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 96.07% | 85.61% | +10.46 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 100.00% | 99.08% | +0.92 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 94.00% | +6.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 99.96% | 94.98% | +4.98 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 44.29% | +55.71 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 77.59% | -77.59 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 75.00% | 90.15% | -15.15 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 50.00% | 85.61% | -35.61 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 99.08% | +0.92 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 94.00% | -94.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 96.49% | 94.98% | +1.51 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 52.63% | 0.00% | +52.63 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 96.96% | 85.71% | +11.24 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.48% | 90.15% | +9.34 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 3.82% | -3.82 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 100.00% | 19.01% | +80.99 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.98% | -13.99 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 49.85% | +50.15 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 60.00% | 77.59% | -17.59 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 20.00% | 0.00% | +20.00 pp | OK |

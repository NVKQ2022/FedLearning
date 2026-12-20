# 🔍 Local–Global Class Gap Diagnostic Report: `03_mod1_dirichlet_a01`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **52** (Vòng cuối `Round 8`: **5** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | **99.72%** | 1.75% | **+97.97** |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **98.66%** | 4.02% | **+94.64** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **51.32%** | 0.00% | **+51.32** |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | **100.00%** | 14.05% | **+85.95** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.67%** | 0.00% | **+91.67** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_UDP` | 14.99% | 39.69% | 100.00% | 9.79% | +90.21 pp |
| 1 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 1 | Client 0 | `Uploading` | 14.99% | 43.25% | 97.00% | 0.00% | +97.00 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 50.21% | 0.00% | +50.21 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 80.15% | 12.00% | +68.15 pp |
| 1 | Client 2 | `DDoS_UDP` | 19.81% | 0.21% | 100.00% | 9.79% | +90.21 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 12.00% | +38.00 pp |
| 1 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 10.81% | +85.25 pp |
| 1 | Client 4 | `DDoS_UDP` | 16.49% | 19.37% | 100.00% | 9.79% | +90.21 pp |
| 1 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.67% | 10.81% | +88.86 pp |
| 2 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 2 | Client 0 | `Uploading` | 14.99% | 43.25% | 98.60% | 0.00% | +98.60 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.90% | 5.59% | +47.31 pp |
| 2 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 0.00% | +94.74 pp |
| 2 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 0.00% | +99.93 pp |
| 3 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 10.92% | +46.64 pp |
| 3 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.23% | 0.00% | +99.23 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.59% | 6.18% | +48.41 pp |
| 3 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 10.92% | +89.08 pp |
| 3 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 0.00% | +97.37 pp |
| 3 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |
| 4 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.51% | 0.00% | +99.51 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.05% | 2.94% | +49.11 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 68.42% | 1.92% | +66.50 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 1.92% | +98.01 pp |
| 5 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 5 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.37% | 0.00% | +99.37 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.97% | 0.98% | +51.99 pp |
| 5 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 97.37% | 6.41% | +90.96 pp |
| 5 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 6.41% | +85.26 pp |
| 6 | Client 0 | `MITM` | 14.99% | 0.19% | 100.00% | 11.57% | +88.43 pp |
| 6 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.58% | 0.00% | +99.58 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.38% | 1.37% | +53.01 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 53.95% | 6.41% | +47.54 pp |
| 6 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 11.57% | +88.43 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 6.41% | +85.26 pp |
| 7 | Client 0 | `Port_Scanning` | 14.99% | 6.18% | 57.56% | 0.00% | +57.56 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.51% | 0.00% | +99.51 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.25% | 0.98% | +52.27 pp |
| 7 | Client 2 | `Port_Scanning` | 19.81% | 27.54% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 6.41% | +89.64 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 6.41% | +93.52 pp |
| 8 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.72% | 1.75% | +97.97 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.66% | 4.02% | +94.64 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 51.32% | 0.00% | +51.32 pp |
| 8 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 14.05% | +85.95 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 16.67% | 14.05% | +2.62 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 41.38% | 55.26% | -13.88 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 43.20% | +14.36 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.72% | 1.75% | +97.97 pp | ⚠️ ALERT |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 99.30% | -99.30 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 98.66% | 4.02% | +94.64 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 72.61% | 59.00% | +13.61 pp | OK |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 39.31% | 100.00% | -60.69 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 85.29% | 94.00% | -8.71 pp | OK |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 99.84% | -17.99 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 59.45% | 55.26% | +4.19 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 84.46% | 78.37% | +6.09 pp | OK |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 92.51% | 85.12% | +7.39 pp | OK |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 91.25% | 99.30% | -8.05 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 99.65% | 59.00% | +40.66 pp | OK |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 100.00% | 94.00% | +6.00 pp | OK |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 94.96% | 99.84% | -4.88 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 43.20% | +56.80 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 78.37% | -78.37 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 50.00% | 99.30% | -49.30 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 50.00% | 59.00% | -9.00 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 97.59% | +2.41 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 21.74% | 100.00% | -78.26 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 94.00% | -94.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 96.49% | 99.84% | -3.34 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 51.32% | 0.00% | +51.32 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 96.02% | 85.12% | +10.90 pp | OK |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.74% | 99.30% | +0.44 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 4.02% | -4.02 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 100.00% | 14.05% | +85.95 pp | ⚠️ ALERT |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 99.84% | -18.85 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 55.26% | +44.74 pp | OK |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.67% | 0.00% | +91.67 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 60.00% | 78.37% | -18.37 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 20.00% | 1.75% | +18.25 pp | OK |

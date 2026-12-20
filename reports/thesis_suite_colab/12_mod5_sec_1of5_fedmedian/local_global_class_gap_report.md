# 🔍 Local–Global Class Gap Diagnostic Report: `12_mod5_sec_1of5_fedmedian`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **84** (Vòng cuối `Round 8`: **11** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **54.38%** | 0.00% | **+54.38** |
| 8 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | **84.32%** | 0.00% | **+84.32** |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | **72.79%** | 0.00% | **+72.79** |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | **83.14%** | 0.00% | **+83.14** |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | **88.97%** | 0.00% | **+88.97** |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | **98.84%** | 0.00% | **+98.84** |
| 8 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | **50.00%** | 0.00% | **+50.00** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **94.74%** | 9.71% | **+85.03** |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | **89.23%** | 0.00% | **+89.23** |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | **100.00%** | 1.80% | **+98.20** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.61%** | 9.71% | **+81.90** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 99.04% | 0.00% | +99.04 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.10% | 0.00% | +54.10 pp |
| 1 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 57.59% | 0.00% | +57.59 pp |
| 1 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 95.10% | 0.00% | +95.10 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.76% | 0.00% | +88.76 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 95.38% | 0.00% | +95.38 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 88.99% | 0.00% | +88.99 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 4.90% | +95.10 pp |
| 2 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 99.68% | 15.22% | +84.46 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.17% | 0.00% | +54.17 pp |
| 2 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 82.84% | 0.00% | +82.84 pp |
| 2 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 15.22% | +84.78 pp |
| 2 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 2 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 85.09% | 0.00% | +85.09 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.58% | 0.00% | +87.58 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 2 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 94.15% | 0.00% | +94.15 pp |
| 2 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 18.18% | +81.82 pp |
| 2 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.24% | 0.00% | +54.24 pp |
| 3 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 74.26% | 0.00% | +74.26 pp |
| 3 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 75.74% | 0.00% | +75.74 pp |
| 3 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 88.31% | 0.00% | +88.31 pp |
| 3 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.44% | 0.00% | +88.44 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 98.96% | 0.00% | +98.96 pp |
| 3 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 94.38% | 0.00% | +94.38 pp |
| 3 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.70% | +99.30 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.09% | 0.00% | +98.09 pp |
| 4 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 75.00% | 0.00% | +75.00 pp |
| 4 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 95.17% | 0.00% | +95.17 pp |
| 4 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 89.61% | 0.00% | +89.61 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 4 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 98.68% | 17.03% | +81.65 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 93.44% | 0.00% | +93.44 pp |
| 4 | Client 4 | `MITM` | 16.49% | 4.50% | 100.00% | 18.18% | +81.82 pp |
| 4 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 1.20% | +98.80 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.61% | 17.03% | +74.57 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.66% | 0.00% | +54.66 pp |
| 5 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 75.91% | 0.00% | +75.91 pp |
| 5 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 76.47% | 0.00% | +76.47 pp |
| 5 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 85.44% | 0.00% | +85.44 pp |
| 5 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 85.33% | 0.00% | +85.33 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 5 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.74% | 0.00% | +92.74 pp |
| 5 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.94% | 0.00% | +98.94 pp |
| 6 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 82.18% | 0.00% | +82.18 pp |
| 6 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 79.41% | 0.00% | +79.41 pp |
| 6 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 88.10% | 0.00% | +88.10 pp |
| 6 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 91.97% | 0.00% | +91.97 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 6 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 55.26% | 15.20% | +40.06 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.51% | 0.00% | +92.51 pp |
| 6 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 15.20% | +84.73 pp |
| 7 | Client 0 | `Uploading` | 14.99% | 43.25% | 99.93% | 7.40% | +92.53 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 99.29% | 0.00% | +99.29 pp |
| 7 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 80.36% | 0.00% | +80.36 pp |
| 7 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 78.68% | 0.00% | +78.68 pp |
| 7 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 88.45% | 0.00% | +88.45 pp |
| 7 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.47% | 0.00% | +87.47 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 98.03% | 0.00% | +98.03 pp |
| 7 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.93% | 0.00% | +89.93 pp |
| 7 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.38% | 0.00% | +54.38 pp |
| 8 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 84.32% | 0.00% | +84.32 pp |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 72.79% | 0.00% | +72.79 pp |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 83.14% | 0.00% | +83.14 pp |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.97% | 0.00% | +88.97 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 98.84% | 0.00% | +98.84 pp |
| 8 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 9.71% | +85.03 pp |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.23% | 0.00% | +89.23 pp |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 1.80% | +98.20 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.61% | 9.71% | +81.90 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 33.37% | +66.63 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 16.67% | 100.00% | -83.33 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 13.79% | 1.80% | +11.99 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 95.83% | -38.27 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 9.71% | -9.71 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.79% | 61.15% | +38.64 pp | OK |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 68.46% | -68.46 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 54.38% | 0.00% | +54.38 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 84.32% | 0.00% | +84.32 pp | ⚠️ ALERT |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 66.67% | 100.00% | -33.33 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 33.37% | +66.63 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 72.79% | 0.00% | +72.79 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.77% | -12.92 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 24.42% | 1.80% | +22.62 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 9.71% | -9.71 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 83.14% | 0.00% | +83.14 pp | ⚠️ ALERT |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 88.97% | 0.00% | +88.97 pp | ⚠️ ALERT |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 81.46% | 68.46% | +13.01 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 98.84% | 0.00% | +98.84 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 33.37% | -33.37 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 99.96% | 94.77% | +5.18 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 95.83% | +4.17 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 47.92% | 68.46% | -20.54 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 17.39% | 33.37% | -15.97 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 83.33% | 94.77% | -11.44 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 94.74% | 9.71% | +85.03 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 89.23% | 0.00% | +89.23 pp | ⚠️ ALERT |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.74% | 68.46% | +31.28 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.77% | -13.79 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 1.80% | +98.20 pp | ⚠️ ALERT |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.61% | 9.71% | +81.90 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 61.15% | -61.15 pp | OK |

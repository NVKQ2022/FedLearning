# 🔍 Local–Global Class Gap Diagnostic Report: `13_mod5_sec_1of5_fedtrimmed`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **85** (Vòng cuối `Round 8`: **11** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | **54.24%** | 0.00% | **+54.24** |
| 8 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | **54.46%** | 0.00% | **+54.46** |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | **75.00%** | 0.00% | **+75.00** |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | **95.03%** | 0.00% | **+95.03** |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | **87.37%** | 0.00% | **+87.37** |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | **50.00%** | 0.00% | **+50.00** |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | **96.05%** | 17.03% | **+79.02** |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | **88.76%** | 0.00% | **+88.76** |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | **100.00%** | 0.10% | **+99.90** |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | **91.67%** | 17.03% | **+74.64** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_TCP` | 14.99% | 9.41% | 100.00% | 12.78% | +87.22 pp |
| 1 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.25% | 0.00% | +53.25 pp |
| 1 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 54.62% | 0.00% | +54.62 pp |
| 1 | Client 1 | `DDoS_TCP` | 35.16% | 14.15% | 100.00% | 12.78% | +87.22 pp |
| 1 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 72.06% | 0.00% | +72.06 pp |
| 1 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 96.57% | 0.00% | +96.57 pp |
| 1 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.90% | 0.00% | +87.90 pp |
| 1 | Client 1 | `XSS` | 35.16% | 12.45% | 83.75% | 2.29% | +81.46 pp |
| 1 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.70% | 0.00% | +89.70 pp |
| 1 | Client 3 | `XSS` | 13.55% | 12.95% | 99.74% | 2.29% | +97.45 pp |
| 1 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 1.80% | +98.20 pp |
| 2 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.95% | 0.00% | +53.95 pp |
| 2 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 55.28% | 0.00% | +55.28 pp |
| 2 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 2 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 96.15% | 0.00% | +96.15 pp |
| 2 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 89.51% | 0.00% | +89.51 pp |
| 2 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.77% | 0.00% | +99.77 pp |
| 2 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.51% | 0.00% | +92.51 pp |
| 2 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 1 | `Backdoor` | 35.16% | 18.36% | 52.54% | 0.00% | +52.54 pp |
| 3 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 77.89% | 0.00% | +77.89 pp |
| 3 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 88.97% | 0.00% | +88.97 pp |
| 3 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 85.02% | 0.00% | +85.02 pp |
| 3 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 90.04% | 0.00% | +90.04 pp |
| 3 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 99.88% | 0.00% | +99.88 pp |
| 3 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.27% | 0.00% | +92.27 pp |
| 3 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 1.30% | +98.70 pp |
| 4 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.74% | 0.00% | +53.74 pp |
| 4 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 82.51% | 0.00% | +82.51 pp |
| 4 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 69.85% | 0.00% | +69.85 pp |
| 4 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 80.34% | 0.00% | +80.34 pp |
| 4 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.69% | 0.00% | +87.69 pp |
| 4 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 4 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 17.95% | +76.79 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 90.40% | 0.00% | +90.40 pp |
| 4 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 5.00% | +94.99 pp |
| 4 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.41% | 17.95% | +73.46 pp |
| 5 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.31% | 0.00% | +54.31 pp |
| 5 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 53.30% | 0.00% | +53.30 pp |
| 5 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 70.59% | 0.00% | +70.59 pp |
| 5 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 96.50% | 0.00% | +96.50 pp |
| 5 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 89.29% | 0.00% | +89.29 pp |
| 5 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 5 | Client 3 | `Ransomware` | 13.55% | 2.54% | 92.11% | 18.68% | +73.42 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 89.46% | 0.00% | +89.46 pp |
| 5 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 8.21% | +91.79 pp |
| 5 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.41% | 18.68% | +72.72 pp |
| 6 | Client 1 | `Backdoor` | 35.16% | 18.36% | 98.87% | 0.00% | +98.87 pp |
| 6 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 85.31% | 0.00% | +85.31 pp |
| 6 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 68.38% | 0.00% | +68.38 pp |
| 6 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 80.55% | 0.00% | +80.55 pp |
| 6 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.76% | 0.00% | +88.76 pp |
| 6 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 6 | Client 3 | `Ransomware` | 13.55% | 2.54% | 94.74% | 17.77% | +76.97 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.27% | 0.00% | +92.27 pp |
| 6 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 3.10% | +96.90 pp |
| 6 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.61% | 17.77% | +73.84 pp |
| 7 | Client 1 | `Backdoor` | 35.16% | 18.36% | 53.25% | 0.00% | +53.25 pp |
| 7 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 83.83% | 0.00% | +83.83 pp |
| 7 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 74.26% | 0.00% | +74.26 pp |
| 7 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 77.82% | 0.00% | +77.82 pp |
| 7 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 88.97% | 0.00% | +88.97 pp |
| 7 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 92.27% | 0.00% | +92.27 pp |
| 7 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 6.21% | +93.79 pp |
| 7 | Client 4 | `Ransomware` | 16.49% | 39.83% | 99.93% | 15.57% | +84.37 pp |
| 8 | Client 1 | `Backdoor` | 35.16% | 18.36% | 54.24% | 0.00% | +54.24 pp |
| 8 | Client 1 | `DDoS_HTTP` | 35.16% | 7.87% | 54.46% | 0.00% | +54.46 pp |
| 8 | Client 1 | `Fingerprinting` | 35.16% | 1.77% | 75.00% | 0.00% | +75.00 pp |
| 8 | Client 1 | `SQL_injection` | 35.16% | 18.32% | 95.03% | 0.00% | +95.03 pp |
| 8 | Client 1 | `Vulnerability_scanner` | 35.16% | 12.66% | 87.37% | 0.00% | +87.37 pp |
| 8 | Client 2 | `DDoS_HTTP` | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 2 | `Fingerprinting` | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp |
| 8 | Client 3 | `Ransomware` | 13.55% | 2.54% | 96.05% | 17.03% | +79.02 pp |
| 8 | Client 3 | `Vulnerability_scanner` | 13.55% | 14.26% | 88.76% | 0.00% | +88.76 pp |
| 8 | Client 4 | `Password` | 16.49% | 31.61% | 100.00% | 0.10% | +99.90 pp |
| 8 | Client 4 | `Ransomware` | 16.49% | 39.83% | 91.67% | 17.03% | +74.64 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_ICMP` | 7 | 14.99% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_TCP` | 312 | 14.99% | 9.41% | 100.00% | 29.56% | +70.44 pp | OK |
| Client 0 | `DDoS_UDP` | 1315 | 14.99% | 39.69% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 6 | 14.99% | 0.19% | 16.67% | 26.45% | -9.78 pp | OK |
| Client 0 | `Password` | 29 | 14.99% | 0.86% | 10.34% | 0.10% | +10.24 pp | OK |
| Client 0 | `Port_Scanning` | 205 | 14.99% | 6.18% | 57.56% | 95.83% | -38.27 pp | OK |
| Client 0 | `Ransomware` | 1 | 14.99% | 0.04% | 0.00% | 17.03% | -17.03 pp | OK |
| Client 0 | `Uploading` | 1433 | 14.99% | 43.25% | 99.58% | 62.90% | +36.68 pp | OK |
| Client 0 | `XSS` | 5 | 14.99% | 0.16% | 0.00% | 62.09% | -62.09 pp | OK |
| Client 1 | `Backdoor` | 1416 | 35.16% | 18.36% | 54.24% | 0.00% | +54.24 pp | ⚠️ ALERT |
| Client 1 | `DDoS_HTTP` | 606 | 35.16% | 7.87% | 54.46% | 0.00% | +54.46 pp | ⚠️ ALERT |
| Client 1 | `DDoS_ICMP` | 3 | 35.16% | 0.02% | 66.67% | 100.00% | -33.33 pp | OK |
| Client 1 | `DDoS_TCP` | 1109 | 35.16% | 14.15% | 100.00% | 29.56% | +70.44 pp | OK |
| Client 1 | `Fingerprinting` | 136 | 35.16% | 1.77% | 75.00% | 0.00% | +75.00 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 865 | 35.16% | 11.57% | 81.85% | 94.65% | -12.80 pp | OK |
| Client 1 | `Password` | 217 | 35.16% | 2.81% | 15.21% | 0.10% | +15.11 pp | OK |
| Client 1 | `Ransomware` | 1 | 35.16% | 0.02% | 0.00% | 17.03% | -17.03 pp | OK |
| Client 1 | `SQL_injection` | 1429 | 35.16% | 18.32% | 95.03% | 0.00% | +95.03 pp | ⚠️ ALERT |
| Client 1 | `Vulnerability_scanner` | 934 | 35.16% | 12.66% | 87.37% | 0.00% | +87.37 pp | ⚠️ ALERT |
| Client 1 | `XSS` | 1052 | 35.16% | 12.45% | 75.67% | 62.09% | +13.58 pp | OK |
| Client 2 | `DDoS_HTTP` | 865 | 19.81% | 19.77% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 2 | `DDoS_ICMP` | 1 | 19.81% | 0.02% | 0.00% | 100.00% | -100.00 pp | OK |
| Client 2 | `DDoS_TCP` | 1 | 19.81% | 0.01% | 0.00% | 29.56% | -29.56 pp | OK |
| Client 2 | `DDoS_UDP` | 9 | 19.81% | 0.21% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 2 | 19.81% | 0.05% | 50.00% | 0.00% | +50.00 pp | ⚠️ ALERT |
| Client 2 | `Normal` | 2241 | 19.81% | 51.20% | 99.96% | 94.65% | +5.31 pp | OK |
| Client 2 | `Port_Scanning` | 1206 | 19.81% | 27.54% | 100.00% | 95.83% | +4.17 pp | OK |
| Client 2 | `SQL_injection` | 4 | 19.81% | 0.10% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `XSS` | 48 | 19.81% | 1.08% | 2.08% | 62.09% | -60.01 pp | OK |
| Client 3 | `DDoS_HTTP` | 2 | 13.55% | 0.07% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `DDoS_ICMP` | 1963 | 13.55% | 65.56% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 23 | 13.55% | 0.77% | 13.04% | 29.56% | -16.52 pp | OK |
| Client 3 | `Fingerprinting` | 1 | 13.55% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 3 | `Normal` | 114 | 13.55% | 3.81% | 82.46% | 94.65% | -12.19 pp | OK |
| Client 3 | `Ransomware` | 76 | 13.55% | 2.54% | 96.05% | 17.03% | +79.02 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 427 | 13.55% | 14.26% | 88.76% | 0.00% | +88.76 pp | ⚠️ ALERT |
| Client 3 | `XSS` | 388 | 13.55% | 12.95% | 99.74% | 62.09% | +37.65 pp | OK |
| Client 4 | `Backdoor` | 1 | 16.49% | 0.02% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 698 | 16.49% | 19.37% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `MITM` | 154 | 16.49% | 4.50% | 100.00% | 26.45% | +73.55 pp | OK |
| Client 4 | `Normal` | 142 | 16.49% | 4.07% | 80.99% | 94.65% | -13.66 pp | OK |
| Client 4 | `Password` | 1132 | 16.49% | 31.61% | 100.00% | 0.10% | +99.90 pp | ⚠️ ALERT |
| Client 4 | `Ransomware` | 1501 | 16.49% | 39.83% | 91.67% | 17.03% | +74.64 pp | ⚠️ ALERT |
| Client 4 | `SQL_injection` | 10 | 16.49% | 0.45% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `Uploading` | 5 | 16.49% | 0.13% | 0.00% | 62.90% | -62.90 pp | OK |

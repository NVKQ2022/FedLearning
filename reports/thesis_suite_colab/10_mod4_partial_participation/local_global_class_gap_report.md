# 🔍 Local–Global Class Gap Diagnostic Report: `10_mod4_partial_participation`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 10 | **Tổng mẫu train ($N$):** 88,363
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **49** (Vòng cuối `Round 8`: **4** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 2 | `Password` | 11.32% | 0.44% | **81.82%** | 0.00% | **+81.82** |
| 8 | Client 2 | `Ransomware` | 11.32% | 6.23% | **52.56%** | 10.35% | **+42.22** |
| 8 | Client 8 | `SQL_injection` | 9.93% | 8.08% | **73.45%** | 0.00% | **+73.45** |
| 8 | Client 9 | `Ransomware` | 11.17% | 16.52% | **100.00%** | 10.35% | **+89.65** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `Fingerprinting` | 2.46% | 4.01% | 63.64% | 6.00% | +57.64 pp |
| 1 | Client 0 | `Ransomware` | 2.46% | 58.68% | 99.69% | 8.61% | +91.08 pp |
| 1 | Client 0 | `Uploading` | 2.46% | 4.27% | 95.65% | 0.00% | +95.65 pp |
| 1 | Client 4 | `Password` | 12.66% | 49.49% | 78.15% | 0.00% | +78.15 pp |
| 1 | Client 4 | `Ransomware` | 12.66% | 0.26% | 66.67% | 8.61% | +58.06 pp |
| 1 | Client 4 | `SQL_injection` | 12.66% | 45.10% | 87.89% | 0.48% | +87.41 pp |
| 1 | Client 7 | `DDoS_TCP` | 12.68% | 0.23% | 100.00% | 5.56% | +94.44 pp |
| 1 | Client 7 | `Fingerprinting` | 12.68% | 0.28% | 54.55% | 6.00% | +48.55 pp |
| 1 | Client 8 | `MITM` | 9.93% | 4.22% | 97.85% | 4.96% | +92.89 pp |
| 1 | Client 8 | `SQL_injection` | 9.93% | 8.08% | 63.84% | 0.48% | +63.36 pp |
| 1 | Client 8 | `Uploading` | 9.93% | 61.40% | 96.81% | 0.00% | +96.81 pp |
| 1 | Client 9 | `Ransomware` | 11.17% | 16.52% | 62.50% | 8.61% | +53.89 pp |
| 2 | Client 1 | `Backdoor` | 7.05% | 59.02% | 93.29% | 0.00% | +93.29 pp |
| 2 | Client 4 | `MITM` | 12.66% | 0.17% | 100.00% | 19.01% | +80.99 pp |
| 2 | Client 4 | `Password` | 12.66% | 49.49% | 75.48% | 0.00% | +75.48 pp |
| 2 | Client 4 | `SQL_injection` | 12.66% | 45.10% | 88.86% | 0.00% | +88.86 pp |
| 2 | Client 6 | `Backdoor` | 2.29% | 21.09% | 95.73% | 0.00% | +95.73 pp |
| 2 | Client 6 | `MITM` | 2.29% | 4.07% | 100.00% | 19.01% | +80.99 pp |
| 2 | Client 9 | `Vulnerability_scanner` | 11.17% | 12.62% | 95.51% | 0.10% | +95.41 pp |
| 3 | Client 8 | `Backdoor` | 9.93% | 13.73% | 95.02% | 0.00% | +95.02 pp |
| 3 | Client 8 | `SQL_injection` | 9.93% | 8.08% | 75.71% | 0.00% | +75.71 pp |
| 3 | Client 9 | `Vulnerability_scanner` | 11.17% | 12.62% | 95.19% | 0.00% | +95.19 pp |
| 4 | Client 1 | `Backdoor` | 7.05% | 59.02% | 99.89% | 0.00% | +99.89 pp |
| 4 | Client 4 | `MITM` | 12.66% | 0.17% | 100.00% | 18.18% | +81.82 pp |
| 4 | Client 4 | `Password` | 12.66% | 49.49% | 86.96% | 3.70% | +83.26 pp |
| 5 | Client 1 | `Backdoor` | 7.05% | 59.02% | 95.38% | 0.00% | +95.38 pp |
| 5 | Client 3 | `Port_Scanning` | 4.17% | 10.94% | 97.06% | 0.00% | +97.06 pp |
| 5 | Client 4 | `Password` | 12.66% | 49.49% | 69.20% | 0.00% | +69.20 pp |
| 5 | Client 4 | `SQL_injection` | 12.66% | 45.10% | 96.85% | 0.00% | +96.85 pp |
| 5 | Client 6 | `Backdoor` | 2.29% | 21.09% | 95.73% | 0.00% | +95.73 pp |
| 5 | Client 6 | `Vulnerability_scanner` | 2.29% | 0.32% | 66.67% | 0.00% | +66.67 pp |
| 6 | Client 1 | `Backdoor` | 7.05% | 59.02% | 95.49% | 0.00% | +95.49 pp |
| 6 | Client 2 | `DDoS_TCP` | 11.32% | 55.36% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 2 | `Password` | 11.32% | 0.44% | 54.55% | 0.00% | +54.55 pp |
| 6 | Client 2 | `Vulnerability_scanner` | 11.32% | 0.64% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 8 | `Backdoor` | 9.93% | 13.73% | 95.02% | 0.00% | +95.02 pp |
| 6 | Client 8 | `SQL_injection` | 9.93% | 8.08% | 73.45% | 0.00% | +73.45 pp |
| 6 | Client 9 | `Vulnerability_scanner` | 11.17% | 12.62% | 97.12% | 0.00% | +97.12 pp |
| 7 | Client 1 | `Backdoor` | 7.05% | 59.02% | 97.80% | 0.00% | +97.80 pp |
| 7 | Client 2 | `DDoS_TCP` | 11.32% | 55.36% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 2 | `Password` | 11.32% | 0.44% | 81.82% | 0.00% | +81.82 pp |
| 7 | Client 2 | `Vulnerability_scanner` | 11.32% | 0.64% | 100.00% | 5.65% | +94.35 pp |
| 7 | Client 4 | `Password` | 12.66% | 49.49% | 93.23% | 0.00% | +93.23 pp |
| 7 | Client 4 | `SQL_injection` | 12.66% | 45.10% | 80.47% | 0.00% | +80.47 pp |
| 7 | Client 9 | `Vulnerability_scanner` | 11.17% | 12.62% | 95.83% | 5.65% | +90.18 pp |
| 8 | Client 2 | `Password` | 11.32% | 0.44% | 81.82% | 0.00% | +81.82 pp |
| 8 | Client 2 | `Ransomware` | 11.32% | 6.23% | 52.56% | 10.35% | +42.22 pp |
| 8 | Client 8 | `SQL_injection` | 9.93% | 8.08% | 73.45% | 0.00% | +73.45 pp |
| 8 | Client 9 | `Ransomware` | 11.17% | 16.52% | 100.00% | 10.35% | +89.65 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 2 | `DDoS_TCP` | 1384 | 11.32% | 55.36% | 100.00% | 39.51% | +60.49 pp | OK |
| Client 2 | `Password` | 11 | 11.32% | 0.44% | 81.82% | 0.00% | +81.82 pp | ⚠️ ALERT |
| Client 2 | `Port_Scanning` | 928 | 11.32% | 37.14% | 55.28% | 100.00% | -44.72 pp | OK |
| Client 2 | `Ransomware` | 156 | 11.32% | 6.23% | 52.56% | 10.35% | +42.22 pp | ⚠️ ALERT |
| Client 2 | `SQL_injection` | 5 | 11.32% | 0.19% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 2 | `Vulnerability_scanner` | 16 | 11.32% | 0.64% | 100.00% | 96.23% | +3.77 pp | OK |
| Client 3 | `DDoS_ICMP` | 757 | 4.17% | 82.52% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 14 | 4.17% | 1.56% | 50.00% | 39.51% | +10.49 pp | OK |
| Client 3 | `DDoS_UDP` | 3 | 4.17% | 0.28% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `MITM` | 7 | 4.17% | 0.56% | 28.57% | 24.79% | +3.78 pp | OK |
| Client 3 | `Port_Scanning` | 102 | 4.17% | 10.94% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Uploading` | 39 | 4.17% | 4.06% | 97.44% | 42.84% | +54.59 pp | OK |
| Client 7 | `Backdoor` | 1 | 12.68% | 0.06% | 0.00% | 43.82% | -43.82 pp | OK |
| Client 7 | `DDoS_HTTP` | 47 | 12.68% | 1.88% | 85.11% | 40.62% | +44.48 pp | OK |
| Client 7 | `DDoS_TCP` | 3 | 12.68% | 0.23% | 100.00% | 39.51% | +60.49 pp | OK |
| Client 7 | `DDoS_UDP` | 1533 | 12.68% | 53.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 7 | `Fingerprinting` | 11 | 12.68% | 0.28% | 81.82% | 22.00% | +59.82 pp | OK |
| Client 7 | `Normal` | 49 | 12.68% | 2.09% | 91.84% | 82.96% | +8.87 pp | OK |
| Client 7 | `Password` | 1 | 12.68% | 0.01% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 7 | `Vulnerability_scanner` | 1082 | 12.68% | 38.62% | 99.17% | 96.23% | +2.94 pp | OK |
| Client 7 | `XSS` | 74 | 12.68% | 3.06% | 75.68% | 92.34% | -16.66 pp | OK |
| Client 8 | `Backdoor` | 301 | 9.93% | 13.73% | 95.02% | 43.82% | +51.19 pp | OK |
| Client 8 | `DDoS_ICMP` | 107 | 9.93% | 4.86% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 8 | `DDoS_TCP` | 16 | 9.93% | 0.72% | 37.50% | 39.51% | -2.01 pp | OK |
| Client 8 | `MITM` | 93 | 9.93% | 4.22% | 97.85% | 24.79% | +73.06 pp | OK |
| Client 8 | `Normal` | 3 | 9.93% | 0.15% | 66.67% | 82.96% | -16.30 pp | OK |
| Client 8 | `Port_Scanning` | 93 | 9.93% | 4.22% | 44.09% | 100.00% | -55.91 pp | OK |
| Client 8 | `SQL_injection` | 177 | 9.93% | 8.08% | 73.45% | 0.00% | +73.45 pp | ⚠️ ALERT |
| Client 8 | `Uploading` | 1348 | 9.93% | 61.40% | 97.26% | 42.84% | +54.41 pp | OK |
| Client 8 | `XSS` | 57 | 9.93% | 2.61% | 54.39% | 92.34% | -37.95 pp | OK |
| Client 9 | `Backdoor` | 97 | 11.17% | 3.95% | 0.00% | 43.82% | -43.82 pp | OK |
| Client 9 | `DDoS_ICMP` | 1105 | 11.17% | 44.75% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 9 | `DDoS_UDP` | 258 | 11.17% | 10.44% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 9 | `Fingerprinting` | 9 | 11.17% | 0.37% | 33.33% | 22.00% | +11.33 pp | OK |
| Client 9 | `Port_Scanning` | 201 | 11.17% | 8.13% | 45.77% | 100.00% | -54.23 pp | OK |
| Client 9 | `Ransomware` | 408 | 11.17% | 16.52% | 100.00% | 10.35% | +89.65 pp | ⚠️ ALERT |
| Client 9 | `Uploading` | 2 | 11.17% | 0.09% | 0.00% | 42.84% | -42.84 pp | OK |
| Client 9 | `Vulnerability_scanner` | 312 | 11.17% | 12.62% | 96.47% | 96.23% | +0.24 pp | OK |
| Client 9 | `XSS` | 77 | 11.17% | 3.13% | 89.61% | 92.34% | -2.73 pp | OK |

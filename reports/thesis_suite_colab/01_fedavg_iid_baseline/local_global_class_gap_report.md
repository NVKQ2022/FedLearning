# 🔍 Local–Global Class Gap Diagnostic Report: `01_fedavg_iid_baseline`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **8** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `Ransomware` | 20.00% | 6.92% | 51.31% | 15.02% | +36.29 pp |
| 1 | Client 3 | `MITM` | 19.99% | 0.77% | 85.29% | 17.36% | +67.94 pp |
| 1 | Client 4 | `MITM` | 19.99% | 0.77% | 94.12% | 17.36% | +76.76 pp |
| 2 | Client 0 | `Ransomware` | 20.01% | 6.92% | 51.96% | 17.22% | +34.74 pp |
| 3 | Client 2 | `Ransomware` | 20.00% | 6.93% | 55.56% | 16.12% | +39.44 pp |
| 3 | Client 3 | `Ransomware` | 19.99% | 6.92% | 55.56% | 16.12% | +39.44 pp |
| 3 | Client 4 | `Ransomware` | 19.99% | 6.92% | 54.58% | 16.12% | +38.46 pp |
| 4 | Client 0 | `Ransomware` | 20.01% | 6.92% | 55.23% | 17.31% | +37.92 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 285 | 20.01% | 6.46% | 1.05% | 35.20% | -34.14 pp | OK |
| Client 0 | `DDoS_HTTP` | 296 | 20.01% | 6.69% | 86.49% | 82.86% | +3.63 pp | OK |
| Client 0 | `DDoS_ICMP` | 395 | 20.01% | 8.93% | 97.47% | 99.65% | -2.18 pp | OK |
| Client 0 | `DDoS_TCP` | 287 | 20.01% | 6.49% | 40.77% | 100.00% | -59.23 pp | OK |
| Client 0 | `DDoS_UDP` | 406 | 20.01% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 28 | 20.01% | 0.64% | 64.29% | 72.00% | -7.71 pp | OK |
| Client 0 | `MITM` | 34 | 20.01% | 0.77% | 26.47% | 100.00% | -73.53 pp | OK |
| Client 0 | `Normal` | 681 | 20.01% | 15.40% | 82.09% | 82.96% | -0.88 pp | OK |
| Client 0 | `Password` | 280 | 20.01% | 6.33% | 71.07% | 79.48% | -8.41 pp | OK |
| Client 0 | `Port_Scanning` | 282 | 20.01% | 6.38% | 98.23% | 51.94% | +46.29 pp | OK |
| Client 0 | `Ransomware` | 306 | 20.01% | 6.92% | 58.82% | 25.37% | +33.46 pp | OK |
| Client 0 | `SQL_injection` | 289 | 20.01% | 6.53% | 68.86% | 76.24% | -7.38 pp | OK |
| Client 0 | `Uploading` | 288 | 20.01% | 6.51% | 65.97% | 59.79% | +6.19 pp | OK |
| Client 0 | `Vulnerability_scanner` | 282 | 20.01% | 6.38% | 86.17% | 87.70% | -1.53 pp | OK |
| Client 0 | `XSS` | 281 | 20.01% | 6.37% | 65.48% | 77.81% | -12.33 pp | OK |
| Client 1 | `Backdoor` | 285 | 20.00% | 6.46% | 48.42% | 35.20% | +13.23 pp | OK |
| Client 1 | `DDoS_HTTP` | 296 | 20.00% | 6.69% | 84.12% | 82.86% | +1.26 pp | OK |
| Client 1 | `DDoS_ICMP` | 395 | 20.00% | 8.93% | 98.48% | 99.65% | -1.16 pp | OK |
| Client 1 | `DDoS_TCP` | 287 | 20.00% | 6.49% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 1 | `DDoS_UDP` | 406 | 20.00% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 28 | 20.00% | 0.63% | 71.43% | 72.00% | -0.57 pp | OK |
| Client 1 | `MITM` | 34 | 20.00% | 0.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Normal` | 680 | 20.00% | 15.40% | 81.76% | 82.96% | -1.20 pp | OK |
| Client 1 | `Password` | 280 | 20.00% | 6.33% | 62.86% | 79.48% | -16.62 pp | OK |
| Client 1 | `Port_Scanning` | 282 | 20.00% | 6.38% | 94.68% | 51.94% | +42.74 pp | OK |
| Client 1 | `Ransomware` | 306 | 20.00% | 6.92% | 13.07% | 25.37% | -12.29 pp | OK |
| Client 1 | `SQL_injection` | 289 | 20.00% | 6.54% | 75.43% | 76.24% | -0.80 pp | OK |
| Client 1 | `Uploading` | 288 | 20.00% | 6.51% | 62.50% | 59.79% | +2.71 pp | OK |
| Client 1 | `Vulnerability_scanner` | 282 | 20.00% | 6.39% | 86.17% | 87.70% | -1.53 pp | OK |
| Client 1 | `XSS` | 282 | 20.00% | 6.37% | 81.56% | 77.81% | +3.75 pp | OK |
| Client 2 | `Backdoor` | 285 | 20.00% | 6.46% | 40.00% | 35.20% | +4.80 pp | OK |
| Client 2 | `DDoS_HTTP` | 296 | 20.00% | 6.69% | 73.65% | 82.86% | -9.21 pp | OK |
| Client 2 | `DDoS_ICMP` | 395 | 20.00% | 8.93% | 99.49% | 99.65% | -0.15 pp | OK |
| Client 2 | `DDoS_TCP` | 287 | 20.00% | 6.49% | 41.81% | 100.00% | -58.19 pp | OK |
| Client 2 | `DDoS_UDP` | 406 | 20.00% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 28 | 20.00% | 0.63% | 71.43% | 72.00% | -0.57 pp | OK |
| Client 2 | `MITM` | 34 | 20.00% | 0.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Normal` | 680 | 20.00% | 15.40% | 84.85% | 82.96% | +1.89 pp | OK |
| Client 2 | `Password` | 280 | 20.00% | 6.33% | 79.64% | 79.48% | +0.16 pp | OK |
| Client 2 | `Port_Scanning` | 282 | 20.00% | 6.38% | 96.81% | 51.94% | +44.87 pp | OK |
| Client 2 | `Ransomware` | 306 | 20.00% | 6.93% | 15.69% | 25.37% | -9.68 pp | OK |
| Client 2 | `SQL_injection` | 289 | 20.00% | 6.54% | 81.66% | 76.24% | +5.42 pp | OK |
| Client 2 | `Uploading` | 288 | 20.00% | 6.51% | 77.43% | 59.79% | +17.64 pp | OK |
| Client 2 | `Vulnerability_scanner` | 282 | 20.00% | 6.39% | 88.65% | 87.70% | +0.95 pp | OK |
| Client 2 | `XSS` | 281 | 20.00% | 6.37% | 79.00% | 77.81% | +1.19 pp | OK |
| Client 3 | `Backdoor` | 285 | 19.99% | 6.46% | 25.26% | 35.20% | -9.93 pp | OK |
| Client 3 | `DDoS_HTTP` | 296 | 19.99% | 6.69% | 83.11% | 82.86% | +0.25 pp | OK |
| Client 3 | `DDoS_ICMP` | 394 | 19.99% | 8.93% | 98.22% | 99.65% | -1.42 pp | OK |
| Client 3 | `DDoS_TCP` | 287 | 19.99% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_UDP` | 406 | 19.99% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 28 | 19.99% | 0.63% | 78.57% | 72.00% | +6.57 pp | OK |
| Client 3 | `MITM` | 34 | 19.99% | 0.77% | 97.06% | 100.00% | -2.94 pp | OK |
| Client 3 | `Normal` | 681 | 19.99% | 15.40% | 92.80% | 82.96% | +9.84 pp | OK |
| Client 3 | `Password` | 280 | 19.99% | 6.33% | 79.29% | 79.48% | -0.19 pp | OK |
| Client 3 | `Port_Scanning` | 282 | 19.99% | 6.38% | 50.71% | 51.94% | -1.23 pp | OK |
| Client 3 | `Ransomware` | 306 | 19.99% | 6.92% | 37.58% | 25.37% | +12.22 pp | OK |
| Client 3 | `SQL_injection` | 289 | 19.99% | 6.53% | 80.62% | 76.24% | +4.39 pp | OK |
| Client 3 | `Uploading` | 287 | 19.99% | 6.51% | 57.49% | 59.79% | -2.29 pp | OK |
| Client 3 | `Vulnerability_scanner` | 282 | 19.99% | 6.38% | 90.07% | 87.70% | +2.37 pp | OK |
| Client 3 | `XSS` | 281 | 19.99% | 6.37% | 69.39% | 77.81% | -8.42 pp | OK |
| Client 4 | `Backdoor` | 285 | 19.99% | 6.46% | 31.93% | 35.20% | -3.27 pp | OK |
| Client 4 | `DDoS_HTTP` | 296 | 19.99% | 6.69% | 84.80% | 82.86% | +1.94 pp | OK |
| Client 4 | `DDoS_ICMP` | 394 | 19.99% | 8.93% | 100.00% | 99.65% | +0.35 pp | OK |
| Client 4 | `DDoS_TCP` | 287 | 19.99% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 406 | 19.99% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 28 | 19.99% | 0.63% | 14.29% | 72.00% | -57.71 pp | OK |
| Client 4 | `MITM` | 34 | 19.99% | 0.77% | 32.35% | 100.00% | -67.65 pp | OK |
| Client 4 | `Normal` | 681 | 19.99% | 15.40% | 83.41% | 82.96% | +0.44 pp | OK |
| Client 4 | `Password` | 280 | 19.99% | 6.33% | 84.29% | 79.48% | +4.81 pp | OK |
| Client 4 | `Port_Scanning` | 282 | 19.99% | 6.38% | 51.77% | 51.94% | -0.16 pp | OK |
| Client 4 | `Ransomware` | 306 | 19.99% | 6.92% | 46.08% | 25.37% | +20.71 pp | OK |
| Client 4 | `SQL_injection` | 289 | 19.99% | 6.53% | 64.71% | 76.24% | -11.53 pp | OK |
| Client 4 | `Uploading` | 287 | 19.99% | 6.51% | 51.22% | 59.79% | -8.57 pp | OK |
| Client 4 | `Vulnerability_scanner` | 282 | 19.99% | 6.38% | 85.82% | 87.70% | -1.88 pp | OK |
| Client 4 | `XSS` | 281 | 19.99% | 6.37% | 82.92% | 77.81% | +5.11 pp | OK |

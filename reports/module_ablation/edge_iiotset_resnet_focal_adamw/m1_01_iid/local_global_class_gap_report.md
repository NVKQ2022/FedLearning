# 🔍 Local–Global Class Gap Diagnostic Report: `m1_01_iid`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,365
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **5** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 3 | `Backdoor` | 19.99% | 6.46% | 55.44% | 0.00% | +55.44 pp |
| 2 | Client 0 | `Ransomware` | 20.01% | 6.92% | 52.29% | 15.57% | +36.72 pp |
| 2 | Client 2 | `Ransomware` | 20.00% | 6.93% | 69.93% | 15.57% | +54.37 pp |
| 6 | Client 0 | `Ransomware` | 20.01% | 6.92% | 56.54% | 18.13% | +38.40 pp |
| 6 | Client 1 | `Ransomware` | 20.00% | 6.92% | 52.61% | 18.13% | +34.48 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `Backdoor` | 285 | 20.01% | 6.46% | 36.49% | 37.55% | -1.06 pp | OK |
| Client 0 | `DDoS_HTTP` | 296 | 20.01% | 6.69% | 86.15% | 85.13% | +1.02 pp | OK |
| Client 0 | `DDoS_ICMP` | 395 | 20.01% | 8.93% | 99.75% | 100.00% | -0.25 pp | OK |
| Client 0 | `DDoS_TCP` | 287 | 20.01% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `DDoS_UDP` | 406 | 20.01% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `Fingerprinting` | 28 | 20.01% | 0.64% | 25.00% | 59.00% | -34.00 pp | OK |
| Client 0 | `MITM` | 34 | 20.01% | 0.77% | 26.47% | 100.00% | -73.53 pp | OK |
| Client 0 | `Normal` | 681 | 20.01% | 15.40% | 82.09% | 82.96% | -0.88 pp | OK |
| Client 0 | `Password` | 280 | 20.01% | 6.33% | 67.50% | 66.97% | +0.53 pp | OK |
| Client 0 | `Port_Scanning` | 282 | 20.01% | 6.38% | 53.55% | 51.94% | +1.61 pp | OK |
| Client 0 | `Ransomware` | 306 | 20.01% | 6.92% | 40.20% | 25.27% | +14.92 pp | OK |
| Client 0 | `SQL_injection` | 289 | 20.01% | 6.53% | 78.20% | 87.49% | -9.29 pp | OK |
| Client 0 | `Uploading` | 288 | 20.01% | 6.51% | 70.14% | 74.49% | -4.35 pp | OK |
| Client 0 | `Vulnerability_scanner` | 282 | 20.01% | 6.38% | 89.36% | 90.77% | -1.41 pp | OK |
| Client 0 | `XSS` | 281 | 20.01% | 6.37% | 80.07% | 76.42% | +3.65 pp | OK |
| Client 1 | `Backdoor` | 285 | 20.00% | 6.46% | 41.75% | 37.55% | +4.21 pp | OK |
| Client 1 | `DDoS_HTTP` | 296 | 20.00% | 6.69% | 86.49% | 85.13% | +1.35 pp | OK |
| Client 1 | `DDoS_ICMP` | 395 | 20.00% | 8.93% | 98.73% | 100.00% | -1.27 pp | OK |
| Client 1 | `DDoS_TCP` | 287 | 20.00% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `DDoS_UDP` | 406 | 20.00% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Fingerprinting` | 28 | 20.00% | 0.63% | 64.29% | 59.00% | +5.29 pp | OK |
| Client 1 | `MITM` | 34 | 20.00% | 0.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 1 | `Normal` | 680 | 20.00% | 15.40% | 81.76% | 82.96% | -1.20 pp | OK |
| Client 1 | `Password` | 280 | 20.00% | 6.33% | 70.71% | 66.97% | +3.75 pp | OK |
| Client 1 | `Port_Scanning` | 282 | 20.00% | 6.38% | 49.65% | 51.94% | -2.29 pp | OK |
| Client 1 | `Ransomware` | 306 | 20.00% | 6.92% | 25.82% | 25.27% | +0.54 pp | OK |
| Client 1 | `SQL_injection` | 289 | 20.00% | 6.54% | 75.78% | 87.49% | -11.71 pp | OK |
| Client 1 | `Uploading` | 288 | 20.00% | 6.51% | 86.11% | 74.49% | +11.62 pp | OK |
| Client 1 | `Vulnerability_scanner` | 282 | 20.00% | 6.39% | 86.88% | 90.77% | -3.89 pp | OK |
| Client 1 | `XSS` | 282 | 20.00% | 6.37% | 76.24% | 76.42% | -0.18 pp | OK |
| Client 2 | `Backdoor` | 285 | 20.00% | 6.46% | 33.33% | 37.55% | -4.22 pp | OK |
| Client 2 | `DDoS_HTTP` | 296 | 20.00% | 6.69% | 83.45% | 85.13% | -1.69 pp | OK |
| Client 2 | `DDoS_ICMP` | 395 | 20.00% | 8.93% | 99.49% | 100.00% | -0.51 pp | OK |
| Client 2 | `DDoS_TCP` | 287 | 20.00% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `DDoS_UDP` | 406 | 20.00% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Fingerprinting` | 28 | 20.00% | 0.63% | 71.43% | 59.00% | +12.43 pp | OK |
| Client 2 | `MITM` | 34 | 20.00% | 0.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 2 | `Normal` | 680 | 20.00% | 15.40% | 84.85% | 82.96% | +1.89 pp | OK |
| Client 2 | `Password` | 280 | 20.00% | 6.33% | 76.43% | 66.97% | +9.46 pp | OK |
| Client 2 | `Port_Scanning` | 282 | 20.00% | 6.38% | 48.58% | 51.94% | -3.35 pp | OK |
| Client 2 | `Ransomware` | 306 | 20.00% | 6.93% | 34.31% | 25.27% | +9.04 pp | OK |
| Client 2 | `SQL_injection` | 289 | 20.00% | 6.54% | 82.70% | 87.49% | -4.79 pp | OK |
| Client 2 | `Uploading` | 288 | 20.00% | 6.51% | 81.94% | 74.49% | +7.46 pp | OK |
| Client 2 | `Vulnerability_scanner` | 282 | 20.00% | 6.39% | 91.49% | 90.77% | +0.72 pp | OK |
| Client 2 | `XSS` | 281 | 20.00% | 6.37% | 77.94% | 76.42% | +1.52 pp | OK |
| Client 3 | `Backdoor` | 285 | 19.99% | 6.46% | 7.02% | 37.55% | -30.53 pp | OK |
| Client 3 | `DDoS_HTTP` | 296 | 19.99% | 6.69% | 91.22% | 85.13% | +6.08 pp | OK |
| Client 3 | `DDoS_ICMP` | 394 | 19.99% | 8.93% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_TCP` | 287 | 19.99% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `DDoS_UDP` | 406 | 19.99% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 3 | `Fingerprinting` | 28 | 19.99% | 0.63% | 28.57% | 59.00% | -30.43 pp | OK |
| Client 3 | `MITM` | 34 | 19.99% | 0.77% | 97.06% | 100.00% | -2.94 pp | OK |
| Client 3 | `Normal` | 681 | 19.99% | 15.40% | 83.26% | 82.96% | +0.30 pp | OK |
| Client 3 | `Password` | 280 | 19.99% | 6.33% | 62.50% | 66.97% | -4.47 pp | OK |
| Client 3 | `Port_Scanning` | 282 | 19.99% | 6.38% | 50.71% | 51.94% | -1.23 pp | OK |
| Client 3 | `Ransomware` | 306 | 19.99% | 6.92% | 42.81% | 25.27% | +17.54 pp | OK |
| Client 3 | `SQL_injection` | 289 | 19.99% | 6.53% | 82.01% | 87.49% | -5.48 pp | OK |
| Client 3 | `Uploading` | 287 | 19.99% | 6.51% | 78.05% | 74.49% | +3.56 pp | OK |
| Client 3 | `Vulnerability_scanner` | 282 | 19.99% | 6.38% | 93.62% | 90.77% | +2.84 pp | OK |
| Client 3 | `XSS` | 281 | 19.99% | 6.37% | 76.87% | 76.42% | +0.45 pp | OK |
| Client 4 | `Backdoor` | 285 | 19.99% | 6.46% | 50.18% | 37.55% | +12.63 pp | OK |
| Client 4 | `DDoS_HTTP` | 296 | 19.99% | 6.69% | 82.09% | 85.13% | -3.04 pp | OK |
| Client 4 | `DDoS_ICMP` | 394 | 19.99% | 8.93% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_TCP` | 287 | 19.99% | 6.49% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `DDoS_UDP` | 406 | 19.99% | 9.19% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Fingerprinting` | 28 | 19.99% | 0.63% | 39.29% | 59.00% | -19.71 pp | OK |
| Client 4 | `MITM` | 34 | 19.99% | 0.77% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Normal` | 681 | 19.99% | 15.40% | 83.41% | 82.96% | +0.44 pp | OK |
| Client 4 | `Password` | 280 | 19.99% | 6.33% | 62.50% | 66.97% | -4.47 pp | OK |
| Client 4 | `Port_Scanning` | 282 | 19.99% | 6.38% | 51.77% | 51.94% | -0.16 pp | OK |
| Client 4 | `Ransomware` | 306 | 19.99% | 6.92% | 13.40% | 25.27% | -11.88 pp | OK |
| Client 4 | `SQL_injection` | 289 | 19.99% | 6.53% | 89.27% | 87.49% | +1.79 pp | OK |
| Client 4 | `Uploading` | 287 | 19.99% | 6.51% | 76.31% | 74.49% | +1.82 pp | OK |
| Client 4 | `Vulnerability_scanner` | 282 | 19.99% | 6.38% | 89.01% | 90.77% | -1.77 pp | OK |
| Client 4 | `XSS` | 281 | 19.99% | 6.37% | 69.39% | 76.42% | -7.02 pp | OK |

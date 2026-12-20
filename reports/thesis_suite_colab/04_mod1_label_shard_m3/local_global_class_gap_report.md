# 🔍 Local–Global Class Gap Diagnostic Report: `04_mod1_label_shard_m3`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,364
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **56** (Vòng cuối `Round 8`: **4** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `SQL_injection` | 16.49% | 39.62% | **100.00%** | 0.87% | **+99.13** |
| 8 | Client 2 | `Ransomware` | 20.00% | 34.62% | **94.77%** | 4.12% | **+90.65** |
| 8 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `Backdoor` | 21.72% | 29.74% | **99.93%** | 5.69% | **+94.24** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `DDoS_UDP` | 16.49% | 55.71% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 0 | `MITM` | 16.49% | 4.67% | 88.24% | 0.00% | +88.24 pp |
| 1 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.39% | +99.61 pp |
| 1 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 12.88% | +87.12 pp |
| 1 | Client 2 | `Ransomware` | 20.00% | 34.62% | 58.37% | 0.00% | +58.37 pp |
| 1 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 90.00% | 0.00% | +90.00 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.86% | 0.00% | +99.86 pp |
| 2 | Client 0 | `DDoS_UDP` | 16.49% | 55.71% | 100.00% | 7.93% | +92.07 pp |
| 2 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 17.33% | +82.67 pp |
| 2 | Client 2 | `Ransomware` | 20.00% | 34.62% | 94.77% | 12.45% | +82.32 pp |
| 2 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 2.24% | +97.76 pp |
| 2 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 1.39% | +98.54 pp |
| 2 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 4.80% | +95.13 pp |
| 2 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 3.40% | +96.60 pp |
| 3 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `Ransomware` | 20.00% | 34.62% | 58.17% | 12.55% | +45.62 pp |
| 3 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 1.95% | +98.05 pp |
| 3 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 3.87% | +96.06 pp |
| 3 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 5.78% | +94.15 pp |
| 3 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 4.00% | +96.00 pp |
| 4 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `Ransomware` | 20.00% | 34.62% | 57.65% | 5.49% | +52.15 pp |
| 4 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 4.68% | +95.32 pp |
| 4 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 10.22% | +89.71 pp |
| 4 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 3.92% | +96.01 pp |
| 4 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 8.51% | +91.49 pp |
| 5 | Client 0 | `MITM` | 16.49% | 4.67% | 91.76% | 0.00% | +91.76 pp |
| 5 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `Ransomware` | 20.00% | 34.62% | 57.65% | 6.14% | +51.51 pp |
| 5 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 12.10% | +87.90 pp |
| 5 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 3.33% | +96.60 pp |
| 5 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 7.51% | +92.49 pp |
| 6 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.58% | +99.42 pp |
| 6 | Client 2 | `Ransomware` | 20.00% | 34.62% | 94.77% | 0.00% | +94.77 pp |
| 6 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 16.68% | +83.32 pp |
| 6 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 7.55% | +92.38 pp |
| 6 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 10.01% | +89.99 pp |
| 7 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.78% | +99.22 pp |
| 7 | Client 2 | `Ransomware` | 20.00% | 34.62% | 57.39% | 0.09% | +57.29 pp |
| 7 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 6.57% | +93.36 pp |
| 7 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 15.32% | +84.68 pp |
| 8 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.87% | +99.13 pp |
| 8 | Client 2 | `Ransomware` | 20.00% | 34.62% | 94.77% | 4.12% | +90.65 pp |
| 8 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 5.69% | +94.24 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_UDP` | 2030 | 16.49% | 55.71% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 0 | `MITM` | 170 | 16.49% | 4.67% | 100.00% | 85.95% | +14.05 pp | OK |
| Client 0 | `SQL_injection` | 1444 | 16.49% | 39.62% | 100.00% | 0.87% | +99.13 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 3403 | 28.28% | 54.46% | 99.94% | 94.77% | +5.17 pp | OK |
| Client 1 | `Uploading` | 1438 | 28.28% | 23.01% | 78.72% | 77.12% | +1.60 pp | OK |
| Client 1 | `XSS` | 1407 | 28.28% | 22.53% | 95.59% | 48.16% | +47.43 pp | OK |
| Client 2 | `DDoS_HTTP` | 1479 | 20.00% | 33.47% | 100.00% | 42.33% | +57.67 pp | OK |
| Client 2 | `Port_Scanning` | 1410 | 20.00% | 31.91% | 53.48% | 95.83% | -42.35 pp | OK |
| Client 2 | `Ransomware` | 1530 | 20.00% | 34.62% | 94.77% | 4.12% | +90.65 pp | ⚠️ ALERT |
| Client 3 | `DDoS_TCP` | 1435 | 13.51% | 48.05% | 100.00% | 25.27% | +74.73 pp | OK |
| Client 3 | `Fingerprinting` | 140 | 13.51% | 4.70% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 1411 | 13.51% | 47.25% | 99.93% | 52.08% | +47.85 pp | OK |
| Client 4 | `Backdoor` | 1427 | 21.72% | 29.74% | 99.93% | 5.69% | +94.24 pp | ⚠️ ALERT |
| Client 4 | `DDoS_ICMP` | 1973 | 21.72% | 41.11% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Password` | 1399 | 21.72% | 29.14% | 100.00% | 22.92% | +77.08 pp | OK |

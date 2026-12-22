# 🔍 Local–Global Class Gap Diagnostic Report: `m1_05_label_shard_m3`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 88,364
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **64** (Vòng cuối `Round 8`: **5** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 0 | `MITM` | 16.49% | 4.67% | **100.00%** | 17.36% | **+82.64** |
| 8 | Client 0 | `SQL_injection` | 16.49% | 39.62% | **100.00%** | 0.48% | **+99.52** |
| 8 | Client 2 | `Ransomware` | 20.00% | 34.62% | **50.00%** | 14.10% | **+35.90** |
| 8 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | **100.00%** | 2.83% | **+97.17** |
| 8 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | **100.00%** | 12.00% | **+88.00** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 0 | `MITM` | 16.49% | 4.67% | 87.06% | 14.88% | +72.18 pp |
| 1 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 0.47% | +99.53 pp |
| 1 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 87.14% | 12.00% | +75.14 pp |
| 1 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 0.00% | +99.93 pp |
| 1 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 1.08% | +98.85 pp |
| 1 | Client 4 | `Password` | 21.72% | 29.14% | 99.86% | 0.00% | +99.86 pp |
| 2 | Client 0 | `MITM` | 16.49% | 4.67% | 95.29% | 0.83% | +94.47 pp |
| 2 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 0.57% | +99.43 pp |
| 2 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 87.14% | 12.00% | +75.14 pp |
| 2 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.86% | 0.00% | +99.86 pp |
| 2 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 0.20% | +99.73 pp |
| 2 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 8.21% | +91.79 pp |
| 3 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 2.48% | +97.52 pp |
| 3 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 0.66% | +99.34 pp |
| 3 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 87.14% | 12.00% | +75.14 pp |
| 3 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 0.49% | +99.44 pp |
| 3 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 11.11% | +88.89 pp |
| 4 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 13.22% | +86.78 pp |
| 4 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 2.46% | +97.54 pp |
| 4 | Client 2 | `Ransomware` | 20.00% | 34.62% | 57.97% | 19.69% | +38.29 pp |
| 4 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp |
| 4 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 0.00% | +99.93 pp |
| 4 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 0.39% | +99.54 pp |
| 4 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 6.71% | +93.29 pp |
| 5 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 17.36% | +82.64 pp |
| 5 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 3.22% | +96.78 pp |
| 5 | Client 2 | `Ransomware` | 20.00% | 34.62% | 94.77% | 16.30% | +78.47 pp |
| 5 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp |
| 5 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 0.00% | +99.93 pp |
| 5 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 0.29% | +99.64 pp |
| 5 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 6.71% | +93.29 pp |
| 6 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 17.36% | +82.64 pp |
| 6 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 3.10% | +96.90 pp |
| 6 | Client 2 | `DDoS_HTTP` | 20.00% | 33.47% | 100.00% | 10.80% | +89.20 pp |
| 6 | Client 2 | `Ransomware` | 20.00% | 34.62% | 57.65% | 12.64% | +45.01 pp |
| 6 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp |
| 6 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 1.19% | +98.74 pp |
| 6 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 1.86% | +98.07 pp |
| 6 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 7.31% | +92.69 pp |
| 7 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 18.18% | +81.82 pp |
| 7 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.19% | +99.81 pp |
| 7 | Client 2 | `Ransomware` | 20.00% | 34.62% | 94.77% | 13.19% | +81.58 pp |
| 7 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 1.07% | +98.93 pp |
| 7 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp |
| 7 | Client 3 | `Vulnerability_scanner` | 13.51% | 47.25% | 99.93% | 3.17% | +96.75 pp |
| 7 | Client 4 | `Backdoor` | 21.72% | 29.74% | 99.93% | 1.37% | +98.56 pp |
| 7 | Client 4 | `Password` | 21.72% | 29.14% | 100.00% | 0.80% | +99.20 pp |
| 8 | Client 0 | `MITM` | 16.49% | 4.67% | 100.00% | 17.36% | +82.64 pp |
| 8 | Client 0 | `SQL_injection` | 16.49% | 39.62% | 100.00% | 0.48% | +99.52 pp |
| 8 | Client 2 | `Ransomware` | 20.00% | 34.62% | 50.00% | 14.10% | +35.90 pp |
| 8 | Client 3 | `DDoS_TCP` | 13.51% | 48.05% | 100.00% | 2.83% | +97.17 pp |
| 8 | Client 3 | `Fingerprinting` | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `DDoS_UDP` | 2030 | 16.49% | 55.71% | 100.00% | 99.93% | +0.07 pp | OK |
| Client 0 | `MITM` | 170 | 16.49% | 4.67% | 100.00% | 17.36% | +82.64 pp | ⚠️ ALERT |
| Client 0 | `SQL_injection` | 1444 | 16.49% | 39.62% | 100.00% | 0.48% | +99.52 pp | ⚠️ ALERT |
| Client 1 | `Normal` | 3403 | 28.28% | 54.46% | 99.97% | 94.77% | +5.20 pp | OK |
| Client 1 | `Uploading` | 1438 | 28.28% | 23.01% | 76.43% | 48.59% | +27.84 pp | OK |
| Client 1 | `XSS` | 1407 | 28.28% | 22.53% | 95.02% | 46.17% | +48.86 pp | OK |
| Client 2 | `DDoS_HTTP` | 1479 | 20.00% | 33.47% | 100.00% | 34.47% | +65.53 pp | OK |
| Client 2 | `Port_Scanning` | 1410 | 20.00% | 31.91% | 100.00% | 51.94% | +48.06 pp | OK |
| Client 2 | `Ransomware` | 1530 | 20.00% | 34.62% | 50.00% | 14.10% | +35.90 pp | ⚠️ ALERT |
| Client 3 | `DDoS_TCP` | 1435 | 13.51% | 48.05% | 100.00% | 2.83% | +97.17 pp | ⚠️ ALERT |
| Client 3 | `Fingerprinting` | 140 | 13.51% | 4.70% | 100.00% | 12.00% | +88.00 pp | ⚠️ ALERT |
| Client 3 | `Vulnerability_scanner` | 1411 | 13.51% | 47.25% | 100.00% | 24.60% | +75.40 pp | OK |
| Client 4 | `Backdoor` | 1427 | 21.72% | 29.74% | 99.93% | 48.53% | +51.40 pp | OK |
| Client 4 | `DDoS_ICMP` | 1973 | 21.72% | 41.11% | 100.00% | 100.00% | +0.00 pp | OK |
| Client 4 | `Password` | 1399 | 21.72% | 29.14% | 100.00% | 22.32% | +77.68 pp | OK |

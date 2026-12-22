# 🔍 Local–Global Class Gap Diagnostic Report: `m1_05_label_shard_m3`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,184
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **58** (Vòng cuối `Round 8`: **7** cảnh báo)

> [!WARNING]
> Phát hiện dấu hiệu **lấn át lớp thiểu số (Minority-Client Dilution)**: một hoặc nhiều client học tốt lớp tấn công cục bộ nhưng bị suy giảm mạnh trên mô hình toàn cục.

## 2. Cảnh báo tại Vòng cuối cùng
| Round | Client | Lớp tấn công | Trọng số gộp ($n_k/N$) | Tỷ lệ lớp tại client | Local Recall (%) | Global Recall (%) | Gap (pp) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 8 | Client 1 | `password` | 14.46% | 65.53% | **92.11%** | 0.00% | **+92.11** |
| 8 | Client 1 | `xss` | 14.46% | 32.76% | **94.79%** | 5.90% | **+88.89** |
| 8 | Client 2 | `scanning` | 14.22% | 33.33% | **90.93%** | 0.45% | **+90.48** |
| 8 | Client 2 | `xss` | 14.22% | 33.33% | **90.21%** | 5.90% | **+84.31** |
| 8 | Client 3 | `ransomware` | 18.95% | 50.00% | **100.00%** | 0.00% | **+100.00** |
| 8 | Client 4 | `injection` | 14.46% | 65.53% | **98.39%** | 0.00% | **+98.39** |
| 8 | Client 4 | `scanning` | 14.46% | 32.76% | **98.79%** | 0.45% | **+98.34** |

## 3. Nhật ký Cảnh báo Tích lũy (Tất cả các Round)
| Round | Client | Class | $n_k/N$ | Client Class % | Local Recall | Global Recall | Gap |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Client 1 | `password` | 14.46% | 65.53% | 92.61% | 0.00% | +92.61 pp |
| 1 | Client 1 | `xss` | 14.46% | 32.76% | 90.36% | 0.00% | +90.36 pp |
| 1 | Client 2 | `backdoor` | 14.22% | 33.33% | 99.21% | 0.00% | +99.21 pp |
| 1 | Client 2 | `xss` | 14.22% | 33.33% | 91.14% | 0.00% | +91.14 pp |
| 1 | Client 3 | `backdoor` | 18.95% | 25.00% | 99.07% | 0.00% | +99.07 pp |
| 1 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 1 | Client 4 | `injection` | 14.46% | 65.53% | 99.00% | 0.00% | +99.00 pp |
| 2 | Client 1 | `password` | 14.46% | 65.53% | 92.39% | 0.00% | +92.39 pp |
| 2 | Client 1 | `xss` | 14.46% | 32.76% | 93.57% | 0.00% | +93.57 pp |
| 2 | Client 2 | `backdoor` | 14.22% | 33.33% | 99.21% | 0.00% | +99.21 pp |
| 2 | Client 2 | `xss` | 14.22% | 33.33% | 88.07% | 0.00% | +88.07 pp |
| 2 | Client 3 | `backdoor` | 18.95% | 25.00% | 99.07% | 0.00% | +99.07 pp |
| 2 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 2 | Client 4 | `injection` | 14.46% | 65.53% | 98.82% | 0.00% | +98.82 pp |
| 3 | Client 1 | `password` | 14.46% | 65.53% | 92.18% | 0.00% | +92.18 pp |
| 3 | Client 1 | `xss` | 14.46% | 32.76% | 94.43% | 0.00% | +94.43 pp |
| 3 | Client 2 | `backdoor` | 14.22% | 33.33% | 99.14% | 0.00% | +99.14 pp |
| 3 | Client 2 | `scanning` | 14.22% | 33.33% | 84.79% | 1.55% | +83.24 pp |
| 3 | Client 2 | `xss` | 14.22% | 33.33% | 91.71% | 0.00% | +91.71 pp |
| 3 | Client 3 | `backdoor` | 18.95% | 25.00% | 99.07% | 0.00% | +99.07 pp |
| 3 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 3 | Client 4 | `injection` | 14.46% | 65.53% | 98.75% | 0.00% | +98.75 pp |
| 3 | Client 4 | `scanning` | 14.46% | 32.76% | 97.00% | 1.55% | +95.45 pp |
| 4 | Client 1 | `password` | 14.46% | 65.53% | 92.21% | 0.00% | +92.21 pp |
| 4 | Client 1 | `xss` | 14.46% | 32.76% | 94.00% | 0.05% | +93.95 pp |
| 4 | Client 2 | `scanning` | 14.22% | 33.33% | 84.21% | 0.15% | +84.06 pp |
| 4 | Client 2 | `xss` | 14.22% | 33.33% | 90.57% | 0.05% | +90.52 pp |
| 4 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 4 | Client 4 | `injection` | 14.46% | 65.53% | 99.04% | 0.00% | +99.04 pp |
| 4 | Client 4 | `scanning` | 14.46% | 32.76% | 94.93% | 0.15% | +94.78 pp |
| 5 | Client 1 | `password` | 14.46% | 65.53% | 92.18% | 0.00% | +92.18 pp |
| 5 | Client 1 | `xss` | 14.46% | 32.76% | 93.79% | 0.05% | +93.74 pp |
| 5 | Client 2 | `scanning` | 14.22% | 33.33% | 90.79% | 0.10% | +90.69 pp |
| 5 | Client 2 | `xss` | 14.22% | 33.33% | 90.64% | 0.05% | +90.59 pp |
| 5 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 5 | Client 4 | `injection` | 14.46% | 65.53% | 98.61% | 0.00% | +98.61 pp |
| 5 | Client 4 | `scanning` | 14.46% | 32.76% | 97.79% | 0.10% | +97.69 pp |
| 6 | Client 1 | `password` | 14.46% | 65.53% | 92.11% | 0.00% | +92.11 pp |
| 6 | Client 1 | `xss` | 14.46% | 32.76% | 95.36% | 5.90% | +89.46 pp |
| 6 | Client 2 | `scanning` | 14.22% | 33.33% | 89.71% | 0.25% | +89.46 pp |
| 6 | Client 2 | `xss` | 14.22% | 33.33% | 90.79% | 5.90% | +84.89 pp |
| 6 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 6 | Client 4 | `injection` | 14.46% | 65.53% | 98.21% | 0.00% | +98.21 pp |
| 6 | Client 4 | `scanning` | 14.46% | 32.76% | 97.07% | 0.25% | +96.82 pp |
| 7 | Client 1 | `password` | 14.46% | 65.53% | 92.18% | 0.00% | +92.18 pp |
| 7 | Client 1 | `xss` | 14.46% | 32.76% | 94.71% | 0.05% | +94.66 pp |
| 7 | Client 2 | `scanning` | 14.22% | 33.33% | 91.50% | 0.15% | +91.35 pp |
| 7 | Client 2 | `xss` | 14.22% | 33.33% | 90.00% | 0.05% | +89.95 pp |
| 7 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 7 | Client 4 | `injection` | 14.46% | 65.53% | 98.82% | 0.00% | +98.82 pp |
| 7 | Client 4 | `scanning` | 14.46% | 32.76% | 96.57% | 0.15% | +96.42 pp |
| 8 | Client 1 | `password` | 14.46% | 65.53% | 92.11% | 0.00% | +92.11 pp |
| 8 | Client 1 | `xss` | 14.46% | 32.76% | 94.79% | 5.90% | +88.89 pp |
| 8 | Client 2 | `scanning` | 14.22% | 33.33% | 90.93% | 0.45% | +90.48 pp |
| 8 | Client 2 | `xss` | 14.22% | 33.33% | 90.21% | 5.90% | +84.31 pp |
| 8 | Client 3 | `ransomware` | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp |
| 8 | Client 4 | `injection` | 14.46% | 65.53% | 98.39% | 0.00% | +98.39 pp |
| 8 | Client 4 | `scanning` | 14.46% | 32.76% | 98.79% | 0.45% | +98.34 pp |

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `ddos` | 1400 | 37.91% | 12.50% | 93.64% | 96.80% | -3.16 pp | OK |
| Client 0 | `dos` | 2800 | 37.91% | 25.00% | 97.64% | 91.90% | +5.74 pp | OK |
| Client 0 | `normal` | 7000 | 37.91% | 62.50% | 99.64% | 96.58% | +3.06 pp | OK |
| Client 1 | `mitm` | 73 | 14.46% | 1.71% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 1 | `password` | 2800 | 14.46% | 65.53% | 92.11% | 0.00% | +92.11 pp | ⚠️ ALERT |
| Client 1 | `xss` | 1400 | 14.46% | 32.76% | 94.79% | 5.90% | +88.89 pp | ⚠️ ALERT |
| Client 2 | `backdoor` | 1400 | 14.22% | 33.33% | 99.14% | 51.50% | +47.64 pp | OK |
| Client 2 | `scanning` | 1400 | 14.22% | 33.33% | 90.93% | 0.45% | +90.48 pp | ⚠️ ALERT |
| Client 2 | `xss` | 1400 | 14.22% | 33.33% | 90.21% | 5.90% | +84.31 pp | ⚠️ ALERT |
| Client 3 | `backdoor` | 1400 | 18.95% | 25.00% | 99.07% | 51.50% | +47.57 pp | OK |
| Client 3 | `ddos` | 1400 | 18.95% | 25.00% | 96.93% | 96.80% | +0.13 pp | OK |
| Client 3 | `ransomware` | 2800 | 18.95% | 50.00% | 100.00% | 0.00% | +100.00 pp | ⚠️ ALERT |
| Client 4 | `injection` | 2800 | 14.46% | 65.53% | 98.39% | 0.00% | +98.39 pp | ⚠️ ALERT |
| Client 4 | `mitm` | 73 | 14.46% | 1.71% | 0.00% | 0.00% | +0.00 pp | OK |
| Client 4 | `scanning` | 1400 | 14.46% | 32.76% | 98.79% | 0.45% | +98.34 pp | ⚠️ ALERT |

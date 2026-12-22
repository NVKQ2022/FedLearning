# 🔍 Local–Global Class Gap Diagnostic Report: `m1_01_iid`

## 1. Tóm tắt Chẩn đoán Tổng hợp
- **Số vòng đã phân tích:** 8 | **Số client:** 5 | **Tổng mẫu train ($N$):** 118,180
- **Ngưỡng cảnh báo:** `local_recall >= 50%`, `global_recall <= 20%`, `gap >= 30 pp`
- **Tổng số cảnh báo qua các vòng:** **0** (Vòng cuối `Round 8`: **0** cảnh báo)

> [!NOTE]
> Không phát hiện cảnh báo Local–Global Class Gap vượt ngưỡng ở vòng cuối cùng.

## 4. Đối chiếu Local vs Global tại Round 8
| Client | Class | Local Support | $n_k/N$ | Tỷ lệ lớp | Local Recall | Global Recall | Gap | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Client 0 | `backdoor` | 560 | 20.00% | 9.48% | 98.39% | 99.15% | -0.76 pp | OK |
| Client 0 | `ddos` | 560 | 20.00% | 9.48% | 85.36% | 87.60% | -2.24 pp | OK |
| Client 0 | `dos` | 560 | 20.00% | 9.48% | 97.50% | 96.85% | +0.65 pp | OK |
| Client 0 | `injection` | 560 | 20.00% | 9.48% | 89.64% | 89.60% | +0.04 pp | OK |
| Client 0 | `mitm` | 30 | 20.00% | 0.49% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 0 | `normal` | 1400 | 20.00% | 23.69% | 97.50% | 95.44% | +2.06 pp | OK |
| Client 0 | `password` | 560 | 20.00% | 9.48% | 83.04% | 82.45% | +0.59 pp | OK |
| Client 0 | `ransomware` | 560 | 20.00% | 9.48% | 96.79% | 93.35% | +3.44 pp | OK |
| Client 0 | `scanning` | 560 | 20.00% | 9.48% | 88.93% | 89.55% | -0.62 pp | OK |
| Client 0 | `xss` | 560 | 20.00% | 9.48% | 88.21% | 88.35% | -0.14 pp | OK |
| Client 1 | `backdoor` | 560 | 20.00% | 9.48% | 98.75% | 99.15% | -0.40 pp | OK |
| Client 1 | `ddos` | 560 | 20.00% | 9.48% | 85.89% | 87.60% | -1.71 pp | OK |
| Client 1 | `dos` | 560 | 20.00% | 9.48% | 96.07% | 96.85% | -0.78 pp | OK |
| Client 1 | `injection` | 560 | 20.00% | 9.48% | 87.50% | 89.60% | -2.10 pp | OK |
| Client 1 | `mitm` | 30 | 20.00% | 0.49% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 1 | `normal` | 1400 | 20.00% | 23.69% | 96.07% | 95.44% | +0.63 pp | OK |
| Client 1 | `password` | 560 | 20.00% | 9.48% | 79.64% | 82.45% | -2.81 pp | OK |
| Client 1 | `ransomware` | 560 | 20.00% | 9.48% | 89.29% | 93.35% | -4.06 pp | OK |
| Client 1 | `scanning` | 560 | 20.00% | 9.48% | 91.43% | 89.55% | +1.88 pp | OK |
| Client 1 | `xss` | 560 | 20.00% | 9.48% | 86.43% | 88.35% | -1.92 pp | OK |
| Client 2 | `backdoor` | 560 | 20.00% | 9.48% | 99.82% | 99.15% | +0.67 pp | OK |
| Client 2 | `ddos` | 560 | 20.00% | 9.48% | 86.79% | 87.60% | -0.81 pp | OK |
| Client 2 | `dos` | 560 | 20.00% | 9.48% | 96.43% | 96.85% | -0.42 pp | OK |
| Client 2 | `injection` | 560 | 20.00% | 9.48% | 88.75% | 89.60% | -0.85 pp | OK |
| Client 2 | `mitm` | 30 | 20.00% | 0.49% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 2 | `normal` | 1400 | 20.00% | 23.69% | 93.64% | 95.44% | -1.80 pp | OK |
| Client 2 | `password` | 560 | 20.00% | 9.48% | 80.36% | 82.45% | -2.09 pp | OK |
| Client 2 | `ransomware` | 560 | 20.00% | 9.48% | 92.86% | 93.35% | -0.49 pp | OK |
| Client 2 | `scanning` | 560 | 20.00% | 9.48% | 90.71% | 89.55% | +1.16 pp | OK |
| Client 2 | `xss` | 560 | 20.00% | 9.48% | 83.93% | 88.35% | -4.42 pp | OK |
| Client 3 | `backdoor` | 560 | 20.00% | 9.48% | 99.29% | 99.15% | +0.14 pp | OK |
| Client 3 | `ddos` | 560 | 20.00% | 9.48% | 85.00% | 87.60% | -2.60 pp | OK |
| Client 3 | `dos` | 560 | 20.00% | 9.48% | 96.96% | 96.85% | +0.11 pp | OK |
| Client 3 | `injection` | 560 | 20.00% | 9.48% | 91.07% | 89.60% | +1.47 pp | OK |
| Client 3 | `mitm` | 30 | 20.00% | 0.49% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 3 | `normal` | 1400 | 20.00% | 23.69% | 91.21% | 95.44% | -4.23 pp | OK |
| Client 3 | `password` | 560 | 20.00% | 9.48% | 74.29% | 82.45% | -8.16 pp | OK |
| Client 3 | `ransomware` | 560 | 20.00% | 9.48% | 96.25% | 93.35% | +2.90 pp | OK |
| Client 3 | `scanning` | 560 | 20.00% | 9.48% | 86.79% | 89.55% | -2.76 pp | OK |
| Client 3 | `xss` | 560 | 20.00% | 9.48% | 90.89% | 88.35% | +2.54 pp | OK |
| Client 4 | `backdoor` | 560 | 20.00% | 9.48% | 98.75% | 99.15% | -0.40 pp | OK |
| Client 4 | `ddos` | 560 | 20.00% | 9.48% | 84.82% | 87.60% | -2.78 pp | OK |
| Client 4 | `dos` | 560 | 20.00% | 9.48% | 96.07% | 96.85% | -0.78 pp | OK |
| Client 4 | `injection` | 560 | 20.00% | 9.48% | 90.00% | 89.60% | +0.40 pp | OK |
| Client 4 | `mitm` | 30 | 20.00% | 0.49% | 0.00% | 0.96% | -0.96 pp | OK |
| Client 4 | `normal` | 1400 | 20.00% | 23.69% | 95.21% | 95.44% | -0.23 pp | OK |
| Client 4 | `password` | 560 | 20.00% | 9.48% | 87.50% | 82.45% | +5.05 pp | OK |
| Client 4 | `ransomware` | 560 | 20.00% | 9.48% | 92.50% | 93.35% | -0.85 pp | OK |
| Client 4 | `scanning` | 560 | 20.00% | 9.48% | 90.54% | 89.55% | +0.99 pp | OK |
| Client 4 | `xss` | 560 | 20.00% | 9.48% | 88.93% | 88.35% | +0.58 pp | OK |

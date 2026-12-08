# 📚 Thư viện Ghi chú Nghiên cứu & Tài liệu Phản biện Khóa luận

Thư mục `notes/` chứa toàn bộ các tài liệu ghi chú học thuật, phân tích phản biện, kiểm toán tài liệu và cẩm nang bảo vệ cho Khóa luận Tốt nghiệp:

> **Đề tài:** *Xây dựng và đánh giá Prototype hệ thống phát hiện xâm nhập IoT sử dụng Federated Learning trong môi trường dữ liệu Non-IID*  
> **Sinh viên:** Nguyễn Việt Kỳ Quân — 23521267  
> **Cán bộ hướng dẫn:** PGS. TS. Lê Trung Quân  
> **Đơn vị:** Khoa Mạng máy tính và Truyền thông, Trường ĐH Công nghệ Thông tin (ĐHQG-HCM)

---

## 🗂️ Danh mục Tài liệu

| Tên File | Chủ đề Nội dung | Mục đích Sử dụng |
| :--- | :--- | :--- |
| [**`2026-12-08_project_progress_log.md`**](file:///home/quan/projects/FedLearning/notes/2026-12-08_project_progress_log.md) | **Nhật ký Tiến độ Tổng hợp Mới nhất (08/12/2026)** | Cập nhật đầy đủ các giai đoạn 6–8: CPU/RAM & Wall-clock timing, 4 kịch bản Local-Only, slide 13 trang, đối chứng `E1_unweighted` (tổng 44 kịch bản), chuẩn hóa văn phong, `42/42` unit tests và việc cần làm trước 17/12/2026. |
| [**`2026-11-22_project_progress_log.md`**](file:///home/quan/projects/FedLearning/notes/2026-11-22_project_progress_log.md) | **Nhật ký Tiến độ Lịch sử (Mốc 22/11/2026)** | Ảnh chụp tiến độ giai đoạn 1–5 (39 kịch bản gRPC & scalability Non-IID trước khi bổ sung Local-Only, Benchmark CPU/RAM và `E1_unweighted`). |
| [**`01_thesis_positioning_and_nature.md`**](file:///home/quan/projects/FedLearning/notes/01_thesis_positioning_and_nature.md) | **Định vị Bản chất & Phạm vi Khoa học** | Phân định ranh giới giữa nghiên cứu thực nghiệm / nguyên mẫu kỹ thuật phân tán với nghiên cứu lý thuyết; tách bạch giữa năng lực kỹ thuật và đóng góp học thuật. |
| [**`02_scientific_merits_and_negative_findings.md`**](file:///home/quan/projects/FedLearning/notes/02_scientific_merits_and_negative_findings.md) | **Giá trị Khoa học Thực chất & Phát hiện Phản nghiệm** | Phân tích 3 đóng góp khoa học lớn: Sự sụp đổ của lớp thiểu số (`Web-based` < 0.5%), Đường cong suy thoái Dirichlet định lượng ($\alpha \le 0.5$), và Đo kiểm tam giác đánh đổi Utility - Cost - Scalability. |
| [**`03_system_vulnerabilities_and_limitations.md`**](file:///home/quan/projects/FedLearning/notes/03_system_vulnerabilities_and_limitations.md) | **Lỗ hổng Hệ thống & Biện pháp Biện minh** | Mổ xẻ 4 điểm yếu chí mạng (Điểm mù Web-based 99%, Khoảng cách mô phỏng gRPC vs Mạng vật lý, Thiên kiến đơn dữ liệu CICIoT2023, Nguy cơ đầu độc trọng số Byzantine) và lập luận phản biện chuẩn mực. |
| [**`04_defense_strategy_and_reviewer_qa.md`**](file:///home/quan/projects/FedLearning/notes/04_defense_strategy_and_reviewer_qa.md) | **Chiến lược Bảo vệ & Bộ 12 Q&A Phản biện (Cập nhật 08/12/2026)** | Đồng bộ theo bản 44 kịch bản: Q&A chuẩn xác về đối chứng `E1_unweighted`, `Local-Only` (`C0–C4`), lưới $\mu$, `Dilution Barrier`, `CPU/RAM/Straggler` và 4 giới hạn kỹ thuật. |
| [**`05_scientific_value_roadmap_and_algorithmic_proposals.md`**](file:///home/quan/projects/FedLearning/notes/05_scientific_value_roadmap_and_algorithmic_proposals.md) | **Lộ trình Nâng tầm Giá trị Khoa học & Đề xuất Thuật toán** | Chi tiết 3 phương án giải quyết điểm nghẽn (Decoupled FL / FedPer, Adaptive Proximal Penalty $\mu_k$, Imbalance-Aware Aggregation), công thức toán học, vị trí code và kế hoạch hành động. |
| [**`paper_audit_and_matrix.md`**](file:///home/quan/projects/FedLearning/notes/paper_audit_and_matrix.md) | **Kiểm toán Tài liệu & Bảng Ma trận Nghiên cứu** | Tổng hợp thẻ trích xuất dữ liệu sâu (Deep Extraction Cards) từ các bài báo nền tảng và bài báo mới (2020–2026). |

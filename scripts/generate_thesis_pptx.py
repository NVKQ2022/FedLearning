#!/usr/bin/env python3
"""
Generate a clean, minimalist thesis defense PowerPoint (21 slides, 16:9).
Palette: pure white background, dark slate text, one subtle navy accent (#1B365D),
hairline gray dividers (#D8DEE6). No flashy gradients or clutter.

All metrics match the final verified 50-page `thesis_report_prototype/main.pdf`.
"""

from __future__ import annotations

import os
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIG_DIR = os.path.join(REPO, "thesis_report_prototype", "figures")
OUT_PATH = os.path.join(REPO, "thesis_report_prototype", "thesis_defense_presentation.pptx")

# Minimalist monochrome + single navy accent palette
WHITE = RGBColor(255, 255, 255)
NAVY = RGBColor(27, 54, 93)       # #1B365D
DARK = RGBColor(30, 41, 59)       # #1E293B
MUTED = RGBColor(100, 116, 139)   # #64748B
RULE = RGBColor(216, 222, 230)    # #D8DEE6
LIGHT_BG = RGBColor(246, 248, 250)  # #F6F8FA

FONT = "Liberation Sans"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def set_bg(slide, color: RGBColor = WHITE) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_line(slide, x, y, w, h=Inches(0.015), color: RGBColor = RULE):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()
    return shp


def add_box(slide, x, y, w, h, text="", size=14, bold=False, italic=False,
            color: RGBColor = DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
            bg: RGBColor | None = None, border: RGBColor | None = None,
            pad_lr=0.05, pad_tb=0.02):
    shp = slide.shapes.add_textbox(x, y, w, h) if (bg is None and border is None) else slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    if bg is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = bg
    elif border is not None:
        shp.fill.background()
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(0.75)
    elif bg is not None:
        shp.line.fill.background()
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(pad_lr)
    tf.margin_right = Inches(pad_lr)
    tf.margin_top = Inches(pad_tb)
    tf.margin_bottom = Inches(pad_tb)
    if text:
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = text
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return shp


def add_bullets(slide, x, y, w, h, items: list[tuple[str, str] | str],
                size=14, space_after=8, color: RGBColor = DARK):
    """items can be plain strings or (bold_prefix, rest) tuples."""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        r_dot = p.add_run()
        r_dot.text = "•  "
        r_dot.font.name = FONT
        r_dot.font.size = Pt(size)
        r_dot.font.bold = True
        r_dot.font.color.rgb = NAVY
        if isinstance(item, tuple):
            lead, rest = item
            r1 = p.add_run()
            r1.text = lead
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = color
            if rest:
                r2 = p.add_run()
                r2.text = rest
                r2.font.name = FONT
                r2.font.size = Pt(size)
                r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = item
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return tb


def add_chrome(slide, title: str, section: str, page_num: int, total_pages: int) -> None:
    set_bg(slide, WHITE)
    # Minimal top accent strip
    add_line(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.06), NAVY)
    add_box(slide, Inches(0.65), Inches(0.26), Inches(9.5), Inches(0.26),
            section.upper(), size=10, bold=True, color=MUTED)
    add_box(slide, Inches(0.65), Inches(0.48), Inches(12.0), Inches(0.55),
            title, size=24, bold=True, color=NAVY)
    add_line(slide, Inches(0.65), Inches(1.06), Inches(12.03), Inches(0.015), RULE)
    # Footer
    add_line(slide, Inches(0.65), Inches(7.00), Inches(12.03), Inches(0.01), RULE)
    add_box(slide, Inches(0.65), Inches(7.06), Inches(9.5), Inches(0.28),
            "FL-IoT-IDS Prototype  |  Khóa luận tốt nghiệp — Nguyễn Việt Kỳ Quân (23521267)",
            size=9, color=MUTED)
    add_box(slide, Inches(11.3), Inches(7.06), Inches(1.38), Inches(0.28),
            f"{page_num} / {total_pages}", size=9, bold=True, color=MUTED, align=PP_ALIGN.RIGHT)


def add_picture_fit(slide, fname: str, x: float, y: float, max_w: float, max_h: float,
                    center: bool = True, border: bool = False):
    """Embed image preserving exact aspect ratio inside (max_w, max_h) inches."""
    path = fname if os.path.isabs(fname) else os.path.join(FIG_DIR, fname)
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w = iw * ratio
    h = ih * ratio
    left = x + (max_w - w) / 2 if center else x
    top = y + (max_h - h) / 2 if center else y
    pic = slide.shapes.add_picture(path, Inches(left), Inches(top), Inches(w), Inches(h))
    if border:
        add_line(slide, Inches(left - 0.01), Inches(top - 0.01), Inches(w + 0.02), Inches(0.01), RULE)
        add_line(slide, Inches(left - 0.01), Inches(top + h), Inches(w + 0.02), Inches(0.01), RULE)
        add_line(slide, Inches(left - 0.01), Inches(top), Inches(0.01), Inches(h), RULE)
        add_line(slide, Inches(left + w), Inches(top), Inches(0.01), Inches(h), RULE)
    return pic


def add_table(slide, x, y, w, h, rows: list[list[str]], col_widths: list[float] | None = None,
              font_size: int = 11, header_bg: RGBColor = NAVY, zebra: bool = True,
              aligns: list | None = None):
    nrows, ncols = len(rows), len(rows[0])
    shp = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shp.table
    tbl.first_row = False
    tbl.horz_banding = False
    if col_widths:
        total = sum(col_widths)
        for j, cw in enumerate(col_widths):
            tbl.columns[j].width = Inches(w * cw / total)
    for i, rdata in enumerate(rows):
        for j, val in enumerate(rdata):
            cell = tbl.cell(i, j)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            cell.fill.solid()
            if i == 0:
                cell.fill.fore_color.rgb = header_bg
            elif zebra and i % 2 == 0:
                cell.fill.fore_color.rgb = LIGHT_BG
            else:
                cell.fill.fore_color.rgb = WHITE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            if aligns:
                p.alignment = aligns[j]
            else:
                p.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = FONT
            r.font.size = Pt(font_size if i > 0 else font_size)
            r.font.bold = (i == 0 or j == 0)
            r.font.color.rgb = WHITE if i == 0 else DARK
    return shp


def build_module_slide(prs, page_num: int, total: int, mod_tag: str, title: str,
                       table_rows: list[list[str]], col_widths: list[float],
                       fig_name: str, takeaway: str, subnote: str = "") -> None:
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(sl, title, f"IV.3 Kết quả kiểm chứng — {mod_tag}", page_num, total)
    row_h = min(2.0, 0.36 * len(table_rows))
    add_table(sl, 0.65, 1.24, 12.03, row_h, table_rows, col_widths=col_widths, font_size=11)
    y_fig = 1.24 + row_h + 0.16
    h_fig = 6.18 - y_fig
    add_picture_fit(sl, fig_name, 0.65, y_fig, 12.03, h_fig, center=True)
    if subnote:
        add_box(sl, Inches(0.65), Inches(6.22), Inches(12.03), Inches(0.24),
                subnote, size=9.5, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
    add_box(sl, Inches(0.65), Inches(6.48), Inches(12.03), Inches(0.44),
            f"Nhận xét: {takeaway}", size=11.5, bold=False, color=DARK,
            bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.14)


def main() -> None:
    prs = new_prs()
    TOTAL = 21

    # 1. Cover Slide
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s, WHITE)
    add_line(s, Inches(0), Inches(0), SLIDE_W, Inches(0.14), NAVY)
    add_box(s, Inches(0.9), Inches(1.15), Inches(11.5), Inches(0.8),
            "ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH  •  TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN\nKHOA MẠNG MÁY TÍNH VÀ TRUYỀN THÔNG",
            size=12, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    add_line(s, Inches(4.5), Inches(2.25), Inches(4.33), Inches(0.025), NAVY)
    add_box(s, Inches(0.9), Inches(2.55), Inches(11.5), Inches(0.42),
            "KHÓA LUẬN TỐT NGHIỆP", size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    add_box(s, Inches(0.9), Inches(3.05), Inches(11.5), Inches(1.75),
            "XÂY DỰNG VÀ ĐÁNH GIÁ PROTOTYPE HỆ THỐNG\nPHÁT HIỆN XÂM NHẬP IoT SỬ DỤNG FEDERATED LEARNING\nTRONG MÔI TRƯỜNG DỮ LIỆU NON-IID",
            size=27, bold=True, color=DARK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_line(s, Inches(2.4), Inches(5.05), Inches(8.53), Inches(0.015), RULE)
    add_box(s, Inches(1.8), Inches(5.35), Inches(4.5), Inches(0.95),
            "Sinh viên thực hiện:\nNguyễn Việt Kỳ Quân  (MSSV: 23521267)",
            size=13.5, color=DARK, align=PP_ALIGN.CENTER)
    add_box(s, Inches(7.0), Inches(5.35), Inches(4.5), Inches(0.95),
            "Giảng viên hướng dẫn:\nPGS.TS Lê Trung Quân",
            size=13.5, color=DARK, align=PP_ALIGN.CENTER)
    add_box(s, Inches(0.9), Inches(6.65), Inches(11.5), Inches(0.35),
            "TP. Hồ Chí Minh, năm 2026", size=12, color=MUTED, align=PP_ALIGN.CENTER)

    # 2. Agenda
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Nội dung trình bày", "Mục lục", 2, TOTAL)
    agenda = [
        ("01", "Bối cảnh, đặt vấn đề và phạm vi", "Lý do chọn FL cho IoT IDS và định vị testbed"),
        ("02", "Dữ liệu & cơ sở tham khảo 6 mô-đun", "Edge-IIoTset, TON_IoT, pipeline CICIoT2023 & điều chỉnh"),
        ("03", "Kiến trúc nguyên mẫu & Web UI", "4 tầng, vòng đời FL 6 trạm, chống rò rỉ, 4 tab giao diện"),
        ("04", "Thiết lập & kết quả kiểm chứng", "22 kịch bản × 2 bộ cấu hình độc lập (M1–M6)"),
        ("05", "Kết luận, giới hạn & hướng phát triển", "Tổng kết 6/6 mô-đun đạt kỳ vọng và 3 hướng mở rộng"),
    ]
    y = 1.45
    for num, head, sub in agenda:
        add_box(s, Inches(1.1), Inches(y), Inches(0.85), Inches(0.72), num,
                size=24, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                bg=LIGHT_BG)
        add_box(s, Inches(2.2), Inches(y + 0.04), Inches(9.8), Inches(0.34), head,
                size=17, bold=True, color=DARK)
        add_box(s, Inches(2.2), Inches(y + 0.38), Inches(9.8), Inches(0.32), sub,
                size=12.5, color=MUTED)
        if num != "05":
            add_line(s, Inches(2.2), Inches(y + 0.84), Inches(9.8), Inches(0.01), RULE)
        y += 1.02

    # 3. Problem Statement
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Bối cảnh & sáu trục vấn đề thực tế của FL-IoT-IDS", "I. Giới thiệu", 3, TOTAL)
    add_box(s, Inches(0.65), Inches(1.28), Inches(12.0), Inches(0.55),
            "Thiết bị IoT/IIoT hạn chế tài nguyên nhưng phải đối mặt nhiều dạng tấn công mạng; Học Liên đoàn (FL) giúp huấn luyện mô hình IDS phân tán mà không gom lưu lượng thô về máy chủ.",
            size=13.5, color=DARK)
    add_table(s, 0.65, 2.02, 12.03, 2.95, [
        ["Trục vấn đề", "Hiện tượng thực tế trong FL-IoT-IDS", "Hệ quả cần mô phỏng"],
        ["1. Statistical Heterogeneity", "Mỗi nút biên thấy phân phối nhãn lệch (Non-IID)", "Client drift, pha loãng lớp hiếm (Class Gap)"],
        ["2. Systems Heterogeneity", "CPU, RAM, băng thông, RTT, mất gói khác nhau", "Độ trễ không đều, cảnh báo tràn RAM"],
        ["3. Communication Efficiency", "Truyền trọng số FP32 qua mạng băng thông hẹp", "Nút cổ chai truyền thông mỗi vòng"],
        ["4. Stragglers & Participation", "Nút chậm kéo dài vòng đồng bộ hoặc bị cắt hạn chót", "Selection bias khi loại nhóm nút yếu"],
        ["5. Security", "Nút bị chiếm quyền gửi cập nhật độc hại", "Sụp đổ mô hình nếu dùng trung bình thường"],
        ["6. Privacy Protection", "Cập nhật trọng số vẫn mang dấu vết thống kê cục bộ", "Đánh đổi giữa nhiễu DP và độ chính xác"],
    ], col_widths=[3.0, 5.1, 3.9], font_size=11.5)
    add_box(s, Inches(0.65), Inches(5.30), Inches(12.03), Inches(1.30),
            "Khoảng trống công cụ hiện tại:\n"
            "•  Nhiều nghiên cứu chỉ đánh giá mô hình trên dữ liệu chia tĩnh, bỏ qua phần cứng–mạng, bảo mật và riêng tư.\n"
            "•  Testbed container nặng (Containernet + tc) khó lặp nhanh kịch bản trên máy đơn; thiếu đường ống chống rò rỉ dữ liệu bảng.",
            size=13, color=DARK, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.22, pad_tb=0.10)

    # 4. Objectives & Scope
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Mục tiêu, định vị & phạm vi thực hiện", "I. Giới thiệu", 4, TOTAL)
    add_box(s, Inches(0.65), Inches(1.35), Inches(5.8), Inches(4.8),
            "", bg=LIGHT_BG, border=RULE)
    add_box(s, Inches(0.95), Inches(1.58), Inches(5.2), Inches(0.38),
            "MỤC TIÊU & ĐỊNH VỊ", size=12, bold=True, color=NAVY)
    add_bullets(s, Inches(0.95), Inches(2.05), Inches(5.2), Inches(3.8), [
        ("Engineering & evaluation testbed: ", "tập trung vào tính tái lập, minh bạch và kiểm chứng đa chiều."),
        ("Một kiến trúc thống nhất: ", "Flower (Ray VCE) + PyTorch + mô hình hóa thời gian kiểu FedScale."),
        ("Nguyên lý NoOp-by-Default: ", "mặc định trung tính, bật từng mô-đun độc lập qua YAML hoặc Python."),
        ("Công cụ vận hành đầy đủ: ", "lưu telemetry từng vòng, chẩn đoán Class Gap và giao diện Web UI."),
    ], size=13.5, space_after=14)

    add_box(s, Inches(6.88), Inches(1.35), Inches(5.8), Inches(4.8),
            "", bg=WHITE, border=RULE)
    add_box(s, Inches(7.18), Inches(1.58), Inches(5.2), Inches(0.38),
            "PHẠM VI & GIỚI HẠN", size=12, bold=True, color=NAVY)
    add_bullets(s, Inches(7.18), Inches(2.05), Inches(5.2), Inches(3.8), [
        ("Horizontal FL đồng bộ theo vòng ", "trên dữ liệu lưu lượng mạng dạng bảng (tabular IoT NIDS)."),
        ("Hai bộ dữ liệu thực nghiệm chính: ", "full Edge-IIoTset và full TON_IoT (pipeline hỗ trợ thêm CICIoT2023)."),
        ("Thực nghiệm kiểm chứng đơn biến: ", "22 kịch bản đồng nhất (K=5, T=8, E=2, seed=42) trên 2 kiến trúc."),
        ("Chưa xét trong phạm vi này: ", "mô phỏng gói tin TCP, tấn công thông đồng, FL bất đồng bộ."),
    ], size=13.5, space_after=14)

    # 5. Datasets
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Dữ liệu thực nghiệm & đặc thù mất cân bằng lớp", "II. Dữ liệu & cơ sở", 5, TOTAL)
    add_table(s, 0.65, 1.38, 12.03, 2.35, [
        ["Bộ dữ liệu", "Số bản ghi", "Cột / Lớp", "Tỷ lệ mất cân bằng", "Lớp thiểu số (<1%)", "Vai trò trong khóa luận"],
        ["Edge-IIoTset (2022)", "157,800", "63 / 15", "24.28 : 1", "MITM (0.77%), Fingerprinting (0.63%)", "Thực nghiệm chính (Bộ A)"],
        ["TON_IoT (2021)", "211,043", "44 / 10", "47.94 : 1", "mitm (0.49%)", "Thực nghiệm chính (Bộ B)"],
        ["CICIoT2023 (2023)", "5,116,391", "39 / 8", "147.11 : 1", "Web-based (0.49%), Brute-force (0.26%)", "Tham chiếu hỗ trợ pipeline"],
    ], col_widths=[2.3, 1.3, 1.15, 1.75, 3.15, 2.38], font_size=11)
    add_bullets(s, Inches(0.65), Inches(4.15), Inches(12.0), Inches(2.4), [
        ("Vì sao không dùng riêng Accuracy? ", "Bỏ qua hoàn toàn các lớp tấn công hiếm (<1%) vẫn có thể đạt Accuracy cao nhờ các lớp đa số — nên khóa luận ưu tiên Macro-F1 và Minority Recall."),
        ("Đa dạng miền đặc trưng: ", "Edge-IIoTset gồm lưu lượng IIoT hỗn hợp (HTTP/MQTT/Modbus); TON_IoT giàu thuộc tính hạng mục Zeek cần mã hóa cô lập trên tập Train."),
        ("Lọc rò rỉ dữ liệu từ gốc: ", "Loại bỏ địa chỉ IP, cổng, mốc thời gian, chuỗi payload thô và nhãn nhị phân phụ trước khi huấn luyện phân tán."),
    ], size=13.5, space_after=14)

    # 6. Module References
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Nguồn tham khảo học thuật & điều chỉnh cho nguyên mẫu", "II. Dữ liệu & cơ sở", 6, TOTAL)
    add_table(s, 0.65, 1.40, 12.03, 4.35, [
        ["Mô-đun", "Công trình gốc", "Mức độ áp dụng", "Điều chỉnh áp dụng trong nguyên mẫu"],
        ["1. Statistical Het.", "McMahan et al. (2017); Hsu et al. (2019)", "Dùng chuẩn + kiểm soát sàn", "Giữ Dirichlet & Label Shard; thêm ngưỡng n_min tránh client rỗng."],
        ["2. Systems Het.", "FedScale (2022); FedProx (2020)", "Tham số hóa; dùng sẵn FedProx", "Thay trace điện thoại bằng hàm tuyến tính theo CPU, RAM, BW, RTT, jitter, loss."],
        ["3. Communication", "Konečný et al. (2016); FedFQ (2024)", "Rút gọn tối ưu đa bit", "Rút về 2 mức FP16/FP32: nén ma trận lớn, giữ FP32 cho bias & chuẩn hóa."],
        ["4. Stragglers", "FedCS (2019)", "Kế thừa khái niệm deadline", "Đặt ngưỡng T_deadline cắt nút chậm để quan sát selection bias."],
        ["5. Security", "Fang et al. (2020); Yin et al. (2018)", "Biến thể đơn giản; dùng sẵn Flower", "Tấn công đảo dấu không thông đồng; phòng thủ dùng FedMedian/FedTrimmedAvg."],
        ["6. Privacy", "Abadi et al. (2016); Andrew et al. (2021)", "Chuyển cấp client; rút gọn AGC", "Cắt chuẩn & nhiễu Gaussian ở mức cập nhật cuối vòng; ngưỡng trượt theo Q_q."],
    ], col_widths=[2.1, 3.0, 2.35, 4.58], font_size=11)
    add_box(s, Inches(0.65), Inches(6.02), Inches(12.03), Inches(0.5),
            "Tất cả 25 tài liệu trong references.bib đều được trích dẫn trực tiếp trong báo cáo.",
            size=11.5, italic=True, color=MUTED, align=PP_ALIGN.CENTER)

    # 7. Architecture Overview
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Kiến trúc tổng quan 4 tầng & khung sáu mô-đun (2–2–2)", "III. Kiến trúc & phương pháp", 7, TOTAL)
    add_picture_fit(s, "fig_arch_overview.png", 0.65, 1.25, 12.03, 4.72, center=True)
    add_box(s, Inches(0.65), Inches(6.10), Inches(12.03), Inches(0.75),
            "•  2 mô-đun môi trường nền (M1, M2)   •   2 mô-đun kết hợp sự cố & chính sách (M4, M5)   •   2 mô-đun giải pháp cắm ghép (M3, M6)\n"
            "•  Mọi mô-đun đóng gói trong FLModules theo nguyên lý NoOp-by-Default, tách biệt khỏi lõi Flower–Ray–PyTorch.",
            size=12, color=DARK, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.18)

    # 8. Round Lifecycle
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Chu trình một vòng FL qua 6 trạm móc nối xác định", "III. Kiến trúc & phương pháp", 8, TOTAL)
    add_picture_fit(s, "fig_arch_round_lifecycle.png", 0.65, 1.32, 12.03, 4.55, center=True)
    add_box(s, Inches(0.65), Inches(6.05), Inches(12.03), Inches(0.76),
            "Thứ tự nhân quả chặt chẽ:  Train → Security (M5) → Privacy (M6) → Compression (M3) → Timing FedScale (M2) → Deadline Check (M4).\n"
            "Kích thước gói tin sau nén quyết định T_comm; tổng thời gian T_comp + T_comm quyết định nút có bị loại quá hạn chót hay không.",
            size=12, color=DARK, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.18)

    # 9. Zero-Leakage Data Pipeline
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Đường ống tiền xử lý dữ liệu bảng chống rò rỉ", "III. Kiến trúc & phương pháp", 9, TOTAL)
    add_picture_fit(s, "fig_arch_data_pipeline.png", 0.65, 1.35, 12.03, 4.52, center=True)
    add_box(s, Inches(0.65), Inches(6.05), Inches(12.03), Inches(0.75),
            "Phân tách sớm tập huấn luyện / kiểm định máy chủ / kiểm thử niêm phong. Mọi bộ điền khuyết, RobustScaler và từ điển mã hóa hạng mục đều chỉ fit trên tập Train trước khi chia cho K client qua Mô-đun 1.",
            size=12, color=DARK, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.18)

    # 10. Web UI Overview (Obs + Compare)
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Giao diện Web UI: Observation Explorer & Compare Scenarios", "IV.1 Hiện thực hệ thống", 10, TOTAL)
    add_picture_fit(s, "fig_webui_observation.png", 0.55, 1.28, 6.02, 4.30, center=True, border=True)
    add_picture_fit(s, "fig_webui_compare.png", 6.76, 1.28, 6.02, 4.30, center=True, border=True)
    add_box(s, Inches(0.55), Inches(5.68), Inches(6.02), Inches(0.32),
            "Observation Explorer — KPI M3/M4, biểu đồ vòng & huy hiệu mô-đun", size=10.5, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
    add_box(s, Inches(6.76), Inches(5.68), Inches(6.02), Inches(0.32),
            "Compare Scenarios — bảng KPI & chồng đường cong đa kịch bản (M5)", size=10.5, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
    add_box(s, Inches(0.55), Inches(6.14), Inches(12.23), Inches(0.62),
            "Xây dựng trên FastAPI + HTML/SVG thuần: tự quét toàn bộ 44 kịch bản ablation, lọc theo bộ dữ liệu / chiến lược / mô-đun, hiển thị cảnh báo Class Gap và lưu bền lịch sử job.",
            size=12, color=DARK, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.18)

    # 11. Web UI Builder
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Giao diện Web UI: Scenario Builder (dựng YAML trực quan)", "IV.1 Hiện thực hệ thống", 11, TOTAL)
    add_picture_fit(s, "fig_webui_builder.png", 0.65, 1.28, 8.35, 5.42, center=True, border=True)
    add_bullets(s, Inches(9.25), Inches(1.55), Inches(3.45), Inches(4.8), [
        ("Training Set preset: ", "chọn nhanh Edge-IIoTset, TON_IoT, CICIoT2023 hoặc Synthetic Demo."),
        ("Client Profile preset: ", "nạp sẵn cấu hình đồng nhất, 0.5 Mbps, 3 tầng hoặc 5 tầng và sửa từng nút."),
        ("Bật đủ 6 mô-đun: ", "chỉ hiện tham số của phương pháp đang chọn."),
        ("Live YAML Preview: ", "tự sinh cấu hình, lưu preset hoặc chạy ngay sang Run / YAML Studio."),
    ], size=12.5, space_after=15)

    # 12. Experimental Setup
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Thiết lập thực nghiệm: 22 kịch bản đồng nhất × 2 bộ độc lập", "IV.2 Kịch bản thử nghiệm", 12, TOTAL)
    add_table(s, 0.65, 1.32, 12.03, 2.35, [
        ["Thuộc tính", "Bộ A: edge_iiotset_resnet_focal_adamw", "Bộ B: ton_iot_cnn1d_focal_adamw"],
        ["Bộ dữ liệu", "Full Edge-IIoTset (157,800 dòng, 15 lớp)", "Full TON_IoT (211,043 dòng, 10 lớp)"],
        ["Kiến trúc mô hình", "TabularResNet (LayerNorm, [128, 64])", "Tabular1DCNN (GroupNorm, [128, 64])"],
        ["Dung lượng FP32 (8 vòng)", "11.662 MB", "3.605 MB"],
        ["Ngưỡng deadline_sec (M4)", "10.0 s (cắt 20% nút chậm nhất/vòng)", "42.0 s (cắt 20% nút chậm nhất/vòng)"],
        ["Môi trường chạy Bộ A", "100% thực thi trên cùng 1 máy CPU local", "Cùng giao thức YAML & seed=42"],
    ], col_widths=[3.1, 4.46, 4.46], font_size=11)
    add_box(s, Inches(0.65), Inches(3.96), Inches(12.03), Inches(0.36),
            "THAM SỐ CỐ ĐỊNH CHUNG", size=11, bold=True, color=NAVY)
    add_box(s, Inches(0.65), Inches(4.32), Inches(12.03), Inches(0.68),
            "K = 5 clients   •   T = 8 rounds   •   E = 2 epochs   •   FocalLoss (γ = 2.0, balanced)   •   AdamW (lr = 1e-3)   •   Dirichlet α = 0.5 (cho M2–M6)   •   seed = 42",
            size=12.5, bold=True, color=DARK, align=PP_ALIGN.CENTER, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE)
    add_box(s, Inches(0.65), Inches(5.26), Inches(12.03), Inches(0.36),
            "HỆ THỐNG CHỈ SỐ ĐÁNH GIÁ CHÍNH", size=11, bold=True, color=NAVY)
    add_bullets(s, Inches(0.65), Inches(5.62), Inches(5.9), Inches(1.2), [
        ("Macro-F1 / Minority Recall: ", "chất lượng cân bằng lớp hiếm."),
        ("Drift L2: ", "độ phân kỳ trọng số client so với server."),
        ("Class-Gap Alerts: ", "số cảnh báo pha loãng lớp cục bộ."),
    ], size=12, space_after=6)
    add_bullets(s, Inches(6.75), Inches(5.62), Inches(5.9), Inches(1.2), [
        ("Effective Upload (MB): ", "dung lượng tải lên thực tế sau nén."),
        ("SimC (s) / P95/Avg: ", "thời gian mạng giả lập & độ lệch đuôi chậm."),
        ("Drop / OOM: ", "tỷ lệ rớt hạn chót & cảnh báo vượt RAM."),
    ], size=12, space_after=6)

    # 13–18. Per-Module Results (exact verified numbers from main.pdf)
    build_module_slide(
        prs, 13, TOTAL, "Mô-đun 1", "Statistical Heterogeneity — Tạo độ lệch Non-IID",
        [
            ["Phương pháp chia dữ liệu", "A: F1 (%)", "A: Drift", "A: Gap", "B: F1 (%)", "B: Drift", "B: Gap"],
            ["m1_01_iid (chia đều)", "74.37", "3.230", "5", "81.74", "1.756", "0"],
            ["m1_02_dirichlet_a10 (α=1.0)", "71.72", "3.419", "16", "79.91", "2.238", "6"],
            ["m1_03_dirichlet_a05 (α=0.5)", "66.80", "3.597", "26", "78.93", "2.495", "9"],
            ["m1_04_dirichlet_a01 (α=0.1)", "55.91", "3.936", "49", "69.43", "2.693", "25"],
            ["m1_05_label_shard_m3 (m=3)", "41.16", "3.076", "64", "27.17", "2.774", "58"],
        ],
        [3.6, 1.4, 1.4, 1.3, 1.4, 1.4, 1.3],
        "fig_ch4_m1.png",
        "Giảm α từ IID → LabelShard (m=3) làm Macro-F1 giảm đơn điệu và cảnh báo Class-Gap tăng liên tục trên cả hai bộ dữ liệu.",
    )

    build_module_slide(
        prs, 14, TOTAL, "Mô-đun 2", "Systems Heterogeneity — Hồ sơ 5 tầng & FedProx",
        [
            ["Cấu hình hạ tầng / chiến lược", "A: F1 (%)", "A: Drift", "A: SimC (s)", "A: P95/Avg", "B: F1 (%)", "B: Drift", "B: SimC (s)", "B: P95/Avg"],
            ["m2_01_homogeneous (FedAvg)", "66.80", "3.597", "2.11", "1.12", "78.93", "2.495", "0.77", "1.50"],
            ["m2_02_hetero_5tier (FedAvg)", "66.94", "3.215", "84.75", "2.19", "80.08", "2.178", "27.83", "2.16"],
            ["m2_03_fedprox_mu005 (FedProx)", "64.38", "0.940", "84.75", "2.14", "69.59", "0.770", "27.83", "1.97"],
        ],
        [3.35, 1.05, 1.05, 1.15, 1.1, 1.05, 1.05, 1.15, 1.1],
        "fig_ch4_m2.png",
        "Hồ sơ 5 tầng làm SimC tăng vọt, P95/Avg > 2.1× và kích hoạt đúng 2 cảnh báo vượt RAM; FedProx (μ=0.05) giảm Drift 3.4× (Bộ A) và 2.8× (Bộ B).",
    )

    build_module_slide(
        prs, 15, TOTAL, "Mô-đun 3", "Communication Efficiency — Nén trọng số @0.5 Mbps",
        [
            ["Phương pháp nén", "A: Upload (MB)", "A: SimC (s)", "A: F1 (%)", "B: Upload (MB)", "B: SimC (s)", "B: F1 (%)"],
            ["m3_01_noop_fp32 (không nén)", "11.662", "40.16", "69.40", "3.605", "12.86", "79.62"],
            ["m3_02_fp16 (ép 16-bit toàn bộ)", "5.831", "20.40", "67.96", "1.803", "6.74", "79.93"],
            ["m3_03_layer_adaptive (lai FP16/32)", "5.959", "20.83", "68.81", "1.830", "6.83", "80.23"],
        ],
        [3.7, 1.45, 1.35, 1.35, 1.45, 1.35, 1.35],
        "fig_ch4_m3.png",
        "FP16 cắt đúng 50.0% tải lên và ~48–49% SimC; LayerAdaptive đạt F1 cao hơn FP16 trên cả hai bộ và giữ Fingerprinting Bộ A ở 73.0% (vs 67.0%).",
    )

    build_module_slide(
        prs, 16, TOTAL, "Mô-đun 4", "Stragglers & Participation — Cắt hạn chót & bán phần",
        [
            ["Chính sách / tham gia vòng", "A: Drop", "A: SimC (s)", "A: Upload", "A: F1 (%)", "B: Drop", "B: SimC (s)", "B: Upload", "B: F1 (%)"],
            ["m4_01_noop_policy (chờ hết)", "0.00", "84.75", "11.662", "66.94", "0.00", "27.83", "3.605", "80.08"],
            ["m4_02_deadline_drop (cắt 20%)", "0.20", "41.61", "11.662", "65.16", "0.20", "3.58", "3.605", "80.00"],
            ["m4_03_partial_06 (chọn 3/5 nút)", "0.00", "2.11", "6.997", "68.92", "0.00", "0.76", "2.163", "81.44"],
        ],
        [3.3, 0.95, 1.15, 1.15, 1.1, 0.95, 1.15, 1.15, 1.1],
        "fig_ch4_m4.png",
        "DeadlineDrop cắt 20% nút chậm giúp giảm mạnh SimC nhưng tăng cảnh báo Class-Gap (20→30 / 15→18); chọn 3/5 client giảm đúng 40% Upload.",
    )

    build_module_slide(
        prs, 17, TOTAL, "Mô-đun 5", "Security — Tấn công SignFlip & phòng thủ bền vững",
        [
            ["Kịch bản tấn công / phòng thủ", "A: F1 (%)", "A: Drift", "A: Gap", "B: F1 (%)", "B: Drift", "B: Gap"],
            ["m5_01_clean_fedavg (sạch)", "66.80", "3.597", "26", "78.93", "2.495", "9"],
            ["m5_02_signflip_1of5_fedavg (20%)", "49.36", "4.769", "88", "72.53", "2.889", "18"],
            ["m5_03_signflip_1of5_fedmedian (20%)", "58.36", "3.806", "34", "79.47", "2.830", "17"],
            ["m5_04_signflip_1of5_fedtrimmed (20%)", "59.20", "3.878", "50", "80.11", "2.683", "24"],
            ["m5_05_signflip_3of5_fedmedian (60%)", "4.72", "24.941", "247", "4.34", "50.262", "126"],
        ],
        [4.1, 1.3, 1.35, 1.25, 1.3, 1.35, 1.25],
        "fig_ch4_m5.png",
        "Tại f = 1/5 (< K/2), FedMedian và FedTrimmedAvg khôi phục rõ Macro-F1; tại f = 3/5 (> K/2), FedMedian sụp đổ (4.72% / 4.34%) đúng lý thuyết.",
    )

    build_module_slide(
        prs, 18, TOTAL, "Mô-đun 6", "Privacy Protection — Riêng tư vi phân cấp client (σ=0.01)",
        [
            ["Cơ chế riêng tư", "A: F1 (%)", "A: Drift", "A: Gap", "B: F1 (%)", "B: Drift", "B: Gap"],
            ["m6_01_noop_privacy (không nhiễu)", "66.80", "3.597", "26", "78.93", "2.495", "9"],
            ["m6_02_gaussian_dp (cắt tĩnh C=1.0)", "59.09", "4.653", "79", "49.59", "4.653", "113"],
            ["m6_03_adaptive_gaussian_dp (trượt Ct)", "56.76", "4.560", "74", "57.10", "4.659", "94"],
        ],
        [4.1, 1.3, 1.35, 1.25, 1.3, 1.35, 1.25],
        "fig_ch4_m6.png",
        "Cả hai cơ chế DP đều tái hiện rõ đánh đổi riêng tư–hữu dụng; AGC-DP giảm số cảnh báo Class-Gap trên cả hai bộ (79→74 và 113→94).",
    )

    # 19. Summary Matrix
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Tổng hợp kiểm chứng cả 6/6 mô-đun", "IV.3 Tổng kết thực nghiệm", 19, TOTAL)
    add_table(s, 0.65, 1.48, 12.03, 4.15, [
        ["Mô-đun", "Kỳ vọng thiết kế cần xác minh", "Bộ A (Edge-IIoTset)", "Bộ B (TON_IoT)"],
        ["M1. Statistical Het.", "Tăng độ lệch → F1 giảm đều, Class-Gap tăng đều", "Đạt (5/5 mức)", "Đạt (5/5 mức)"],
        ["M2. Systems Het.", "Bật 5 tầng → SimC tăng, có OOM; FedProx giảm Drift", "Đạt (3.4×)", "Đạt (2.8×)"],
        ["M3. Comm. Efficiency", "Nén cắt ~50% tải lên & SimC trên băng thông 0.5 Mbps", "Đạt (−50%)", "Đạt (−50%)"],
        ["M4. Stragglers", "Cắt nút chậm giảm SimC; chọn 3/5 giảm 40% Upload", "Đạt", "Đạt"],
        ["M5. Security", "1/5 lọc được tấn công; 3/5 vượt ngưỡng K/2 sụp đổ", "Đạt (4.7%)", "Đạt (4.3%)"],
        ["M6. Privacy", "Bật nhiễu DP → F1 giảm, Drift và Class-Gap tăng", "Đạt", "Đạt"],
    ], col_widths=[2.7, 5.5, 1.9, 1.9], font_size=12)
    add_box(s, Inches(0.65), Inches(5.92), Inches(12.03), Inches(0.72),
            "Kết luận chương IV: Nguyên mẫu hoạt động ổn định và nhất quán trên hai bộ dữ liệu & hai kiến trúc mạng độc lập (44 kết quả kịch bản), sẵn sàng làm công cụ đánh giá FL-IoT-IDS tái lập.",
            size=13, bold=True, color=NAVY, bg=LIGHT_BG, border=RULE, anchor=MSO_ANCHOR.MIDDLE, pad_lr=0.20)

    # 20. Conclusions, Limitations & Future Works
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(s, "Kết luận, giới hạn & hướng phát triển", "V. Kết luận", 20, TOTAL)
    # 3 clean columns
    cols = [
        ("KẾT LUẬN CHÍNH", [
            "Xây dựng thành công nguyên mẫu FL-IoT-IDS thống nhất (Flower Ray VCE + PyTorch + FedScale).",
            "Tích hợp 6 mô-đun theo nguyên lý NoOp-by-Default và đường ống chống rò rỉ.",
            "Hoàn thiện Web UI 4 tab hỗ trợ dựng kịch bản, theo dõi, so sánh & lưu lịch sử job.",
            "Kiểm chứng đạt kỳ vọng 6/6 mô-đun trên Edge-IIoTset và TON_IoT.",
        ]),
        ("GIỚI HẠN HIỆN TẠI", [
            "Mô phỏng logic chưa xét nghẽn TCP động hoặc tranh chấp vô tuyến.",
            "Thực nghiệm đơn biến, đơn hạt giống (seed=42), K=5, T=8 trên 2 dataset.",
            "CICIoT2023 (5.11M dòng) mới hỗ trợ ở đường ống tiền xử lý.",
            "Cơ chế tham chiếu chưa gồm tấn công thông đồng, suy ngược hay FL bất đồng bộ.",
        ]),
        ("HƯỚNG PHÁT TRIỂN", [
            "Chạy đủ 22 kịch bản trên CICIoT2023 và bổ sung nhiều hạt giống ngẫu nhiên.",
            "Thử nghiệm phối hợp cặp mô-đun (nút chậm + Non-IID nặng; nén + DP).",
            "Mở rộng thêm phương pháp qua hợp đồng src/base/modules.py (poison_data, select_clients).",
        ]),
    ]
    xs = [0.65, 4.78, 8.91]
    for x, (hdr, pts) in zip(xs, cols):
        add_box(s, Inches(x), Inches(1.42), Inches(3.77), Inches(5.05), "", bg=LIGHT_BG if hdr == "KẾT LUẬN CHÍNH" else WHITE, border=RULE)
        add_line(s, Inches(x), Inches(1.42), Inches(3.77), Inches(0.05), NAVY)
        add_box(s, Inches(x + 0.22), Inches(1.66), Inches(3.33), Inches(0.36), hdr, size=12, bold=True, color=NAVY)
        add_bullets(s, Inches(x + 0.22), Inches(2.15), Inches(3.33), Inches(4.1), pts, size=12.5, space_after=14)

    # 21. Thank You / Q&A
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s, WHITE)
    add_line(s, Inches(0), Inches(0), SLIDE_W, Inches(0.14), NAVY)
    add_line(s, Inches(4.6), Inches(2.65), Inches(4.13), Inches(0.025), NAVY)
    add_box(s, Inches(0.9), Inches(2.90), Inches(11.5), Inches(0.95),
            "Cảm ơn Quý Thầy/Cô đã lắng nghe", size=34, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_box(s, Inches(0.9), Inches(3.92), Inches(11.5), Inches(0.55),
            "Hỏi đáp & Thảo luận (Q&A)", size=18, color=MUTED, align=PP_ALIGN.CENTER)
    add_line(s, Inches(4.6), Inches(4.70), Inches(4.13), Inches(0.015), RULE)
    add_box(s, Inches(0.9), Inches(5.00), Inches(11.5), Inches(0.75),
            "Nguyễn Việt Kỳ Quân  •  MSSV: 23521267  •  GVHD: PGS.TS Lê Trung Quân\nKhoa Mạng máy tính và Truyền thông — Trường ĐH Công nghệ Thông tin, ĐHQG-HCM",
            size=12, color=MUTED, align=PP_ALIGN.CENTER)

    prs.save(OUT_PATH)
    print(f"SAVED: {OUT_PATH} ({len(prs.slides)} slides, {os.path.getsize(OUT_PATH)/1024:.0f} KB)")


if __name__ == "__main__":
    main()

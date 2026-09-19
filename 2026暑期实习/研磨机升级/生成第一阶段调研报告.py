from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(r"D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian")
PROJECT = ROOT / "2026暑期实习" / "研磨机升级"
IMG = PROJECT / "images"
OUT = PROJECT / "光通信研磨机_第一阶段调研_结构用途工作模式与痛点.docx"
WORK = Path(r"C:\Users\MoMoJee\AppData\Local\Temp\codex_grinder_report")
WORK.mkdir(parents=True, exist_ok=True)

FONT = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

BLUE = "1F4E79"
MID_BLUE = "2E74B5"
PALE_BLUE = "EAF2F8"
LIGHT_BLUE = "DDEBF7"
PALE_GOLD = "FFF4CE"
PALE_RED = "FCE4D6"
PALE_GREEN = "E2F0D9"
GREY = "666666"
TEXT = "1F1F1F"


def pil_font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT, size)


def pil_color(value):
    return "#" + value if isinstance(value, str) and len(value) == 6 and not value.startswith("#") else value


def center_text(draw, box, text, font, fill=TEXT):
    left, top, right, bottom = box
    bbox = draw.multiline_textbbox((0, 0), text, font=font, spacing=5, align="center")
    x = (left + right - (bbox[2] - bbox[0])) / 2
    y = (top + bottom - (bbox[3] - bbox[1])) / 2
    draw.multiline_text((x, y), text, font=font, fill=pil_color(fill), spacing=5, align="center")


def rounded_box(draw, box, fill, outline, text, size=30, bold=False):
    draw.rounded_rectangle(box, radius=22, fill=pil_color(fill), outline=pil_color(outline), width=3)
    center_text(draw, box, text, pil_font(size, bold), TEXT)


def arrow(draw, start, end, fill=BLUE):
    fill = pil_color(fill)
    draw.line([start, end], fill=fill, width=6)
    x0, y0 = end
    x1, y1 = start
    if abs(x0 - x1) >= abs(y0 - y1):
        sign = 1 if x0 > x1 else -1
        pts = [(x0, y0), (x0 - 22 * sign, y0 - 13), (x0 - 22 * sign, y0 + 13)]
    else:
        sign = 1 if y0 > y1 else -1
        pts = [(x0, y0), (x0 - 13, y0 - 22 * sign), (x0 + 13, y0 - 22 * sign)]
    draw.polygon(pts, fill=fill)


def make_structure_diagram(path):
    im = Image.new("RGB", (1800, 920), "white")
    d = ImageDraw.Draw(im)
    center_text(d, (0, 25, 1800, 100), "光纤端面研磨机：结构—过程—质量的关联", pil_font(40, True), BLUE)

    blocks = [
        ((80, 185, 390, 350), PALE_BLUE, "动力与传动\n电机 / 减速或行星齿轮"),
        ((500, 185, 810, 350), LIGHT_BLUE, "研磨承载\n盘、垫、研磨膜/磨料"),
        ((920, 185, 1230, 350), PALE_GOLD, "加载与夹具\n砝码/气缸、夹具、定位"),
        ((1340, 185, 1650, 350), PALE_GREEN, "控制与安全\n时间、转速、压力、急停"),
    ]
    for box, fill, label in blocks:
        rounded_box(d, box, fill, BLUE, label, 28, True)
    for x in (390, 810, 1230):
        arrow(d, (x + 18, 267), (x + 92, 267))

    rounded_box(d, (455, 475, 1345, 660), "F7FBFE", BLUE,
                "相对运动 + 接触压力 + 磨料状态 + 作用时间\n共同决定局部材料去除与端面几何", 36, True)
    for x in (235, 655, 1075, 1495):
        arrow(d, (x, 350), (900 if x in (655, 1075) else x, 475))

    quality = [
        (150, "表面缺陷\n划痕、崩边、残留"),
        (540, "端面几何\n曲率半径、顶点偏移、纤高"),
        (930, "光学性能\n插入损耗 IL、回波损耗 RL"),
        (1320, "批间一致性\n良率、节拍、可追溯性"),
    ]
    for x, label in quality:
        rounded_box(d, (x, 750, x + 330, 880), "F3F6F9", "7F8C8D", label, 24, False)
        arrow(d, (900, 660), (x + 165, 750), "7F8C8D")
    im.save(path)


def make_process_diagram(path):
    im = Image.new("RGB", (1800, 980), "white")
    d = ImageDraw.Draw(im)
    center_text(d, (0, 25, 1800, 95), "典型端面研磨流程与失控点（自绘）", pil_font(40, True), BLUE)
    steps = [
        (90, PALE_BLUE, "装夹与\n参数调用", "装夹偏心\n配方误选"),
        (405, PALE_GOLD, "粗研磨\n去除余量", "压力/速度过大\n磨料带入"),
        (720, "E2F0D9", "中研磨\n修正几何", "垫面磨损\n轨迹覆盖不足"),
        (1035, "FCE4D6", "精研磨\n降低粗糙度", "残留颗粒\n微划痕"),
        (1350, "EDE7F6", "清洗、干燥\n与检验", "交叉污染\n漏检/误判"),
    ]
    for i, (x, fill, title, risk) in enumerate(steps):
        rounded_box(d, (x, 190, x + 260, 410), fill, BLUE, title, 30, True)
        center_text(d, (x, 465, x + 260, 565), "主要风险：\n" + risk, pil_font(22), "9B1C1C")
        if i < len(steps) - 1:
            arrow(d, (x + 260, 300), (x + 305, 300))
    rounded_box(d, (260, 675, 1540, 845), "F7FBFE", "7F8C8D",
                "关键原则：每一道次切换前后都要控制“夹具、研磨膜/磨料、清洗液、端面状态”。\n"
                "若只在最后检验，缺陷很难回溯到压力、轨迹、耗材或清洗环节。", 32, False)
    im.save(path)


def make_pain_map(path):
    im = Image.new("RGB", (1800, 1050), "white")
    d = ImageDraw.Draw(im)
    center_text(d, (0, 20, 1800, 90), "从结构与工作过程推导的痛点地图（橙色：老师 PPT 已点出）", pil_font(38, True), BLUE)
    columns = [
        (80, "加载", ["离散砝码调压\n无实时反馈", "单点加载与装夹误差\n导致受力不均"]),
        (420, "运动", ["齿轮间隙/转速波动", "轨迹覆盖不均\n盘垫局部磨损"]),
        (760, "耗材", ["研磨膜寿命无量化", "多粒度切换的\n磨料串带"]),
        (1100, "清洗", ["清洗、干燥与转运\n人工依赖", "碎屑/液体残留\n与静电吸附"]),
        (1440, "信息", ["参数与良率不关联", "终检缺陷难回溯\n缺少过程记录"]),
    ]
    for idx, (x, title, notes) in enumerate(columns):
        d.rounded_rectangle((x, 150, x + 280, 235), radius=18, fill=pil_color(BLUE))
        center_text(d, (x, 150, x + 280, 235), title, pil_font(33, True), "white")
        for j, note in enumerate(notes):
            y = 300 + j * 250
            fill = "FFF2CC" if title == "清洗" else "F3F6F9"
            outline = "C55A11" if title == "清洗" else "7F8C8D"
            rounded_box(d, (x, y, x + 280, y + 175), fill, outline, note, 25, False)
            arrow(d, (x + 140, 235), (x + 140, y), outline)
    rounded_box(d, (170, 845, 1630, 985), "FCE4D6", "C55A11",
                "共同后果：端面缺陷 / 几何离散 / 插损与回损波动 / 人工节拍受限 / 不良原因难定位", 32, True)
    for x in (220, 560, 900, 1240, 1580):
        arrow(d, (x, 725), (900, 845), "C55A11")
    im.save(path)


def set_run_font(run, name="Microsoft YaHei", size=None, color=None, bold=None, italic=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:ascii"), name)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), name)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=120, bottom=90, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_cell_width(cell, width_dxa):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width_dxa))
    tc_w.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths, indent=120):
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent))
    tbl_ind.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    for col, w in zip(grid.gridCol_lst, widths):
        col.set(qn("w:w"), str(w))
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            set_cell_width(cell, w)
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_paragraph_format(p, before=0, after=6, line=1.25, align=None):
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align


def add_para(doc, text="", size=11, bold_prefix=None, italic=False, color=TEXT, before=0, after=6, align=None, style=None):
    p = doc.add_paragraph(style=style)
    set_paragraph_format(p, before, after, 1.25, align)
    if bold_prefix and text.startswith(bold_prefix):
        r1 = p.add_run(bold_prefix)
        set_run_font(r1, size=size, color=color, bold=True)
        r2 = p.add_run(text[len(bold_prefix):])
        set_run_font(r2, size=size, color=color, italic=italic)
    else:
        r = p.add_run(text)
        set_run_font(r, size=size, color=color, italic=italic)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    set_paragraph_format(p, 0, 4, 1.25)
    r = p.add_run(text)
    set_run_font(r, size=10.8, color=TEXT)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    set_paragraph_format(p, 0, 4, 1.25)
    r = p.add_run(text)
    set_run_font(r, size=10.8, color=TEXT)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, size={1: 16, 2: 13, 3: 12}[level], color=BLUE if level < 3 else "1F4D78", bold=True)
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    set_paragraph_format(p, 2, 8, 1.15, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run(text)
    set_run_font(r, size=9.2, color=GREY, italic=True)
    return p


def add_figure(doc, path, width, caption):
    p = doc.add_paragraph()
    set_paragraph_format(p, 4, 0, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    p.paragraph_format.keep_together = True
    picture = p.add_run().add_picture(str(path), width=Inches(width))
    picture._inline.docPr.set("descr", caption)
    picture._inline.docPr.set("title", caption.split("（")[0])
    add_caption(doc, caption)


def add_note_box(doc, lead, text, fill="F4F6F9"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    set_table_geometry(table, [9360])
    cell = table.cell(0, 0)
    shade(cell, fill)
    p = cell.paragraphs[0]
    set_paragraph_format(p, 2, 2, 1.2)
    r1 = p.add_run(lead)
    set_run_font(r1, size=10.8, color=BLUE, bold=True)
    r2 = p.add_run(text)
    set_run_font(r2, size=10.8, color=TEXT)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    r_pr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    r_pr.append(u)
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Microsoft YaHei")
    fonts.set(qn("w:hAnsi"), "Microsoft YaHei")
    fonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    r_pr.append(fonts)
    new_run.append(r_pr)
    t = OxmlElement("w:t")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)
    set_run_font(run, size=9, color=GREY)


def style_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.78)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.78)
    section.right_margin = Inches(0.78)
    section.header_distance = Inches(0.30)
    section.footer_distance = Inches(0.32)
    section.different_first_page_header_footer = True

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.8)
    normal.font.color.rgb = RGBColor.from_string(TEXT)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    for level, size, before, after, color in [(1, 16, 18, 10, MID_BLUE), (2, 13, 14, 7, MID_BLUE), (3, 12, 10, 5, BLUE)]:
        st = styles[f"Heading {level}"]
        st.font.name = "Microsoft YaHei"
        st._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor.from_string(color)
        st.font.bold = True
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.line_spacing = 1.25

    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_paragraph_format(hp, 0, 0, 1.0)
    r = hp.add_run("2026 暑期实习  |  光通信研磨机升级·第一阶段调研")
    set_run_font(r, size=8.8, color=GREY)
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_format(fp, 0, 0, 1.0)
    r = fp.add_run("第 ")
    set_run_font(r, size=9, color=GREY)
    add_page_number(fp)
    r = fp.add_run(" 页")
    set_run_font(r, size=9, color=GREY)


def add_matrix_table(doc, headers, rows, widths, header_fill=LIGHT_BLUE):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    set_table_geometry(table, widths)
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for cell, text in zip(hdr.cells, headers):
        shade(cell, header_fill)
        p = cell.paragraphs[0]
        set_paragraph_format(p, 0, 0, 1.15, WD_ALIGN_PARAGRAPH.CENTER)
        r = p.add_run(text)
        set_run_font(r, size=9.6, color=BLUE, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for cell, text in zip(cells, row):
            p = cell.paragraphs[0]
            set_paragraph_format(p, 0, 0, 1.18)
            r = p.add_run(text)
            set_run_font(r, size=9.4, color=TEXT)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def build():
    structure = WORK / "structure_quality_chain.png"
    process = WORK / "process_risks.png"
    pain_map = WORK / "pain_map.png"
    make_structure_diagram(structure)
    make_process_diagram(process)
    make_pain_map(pain_map)

    doc = Document()
    style_document(doc)

    # Cover
    doc.add_paragraph().paragraph_format.space_after = Pt(18)
    p = doc.add_paragraph()
    set_paragraph_format(p, 0, 5, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("2026 暑期实习 · 研磨机升级项目")
    set_run_font(r, size=13, color=MID_BLUE, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, 0, 10, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("光通信研磨机")
    set_run_font(r, size=29, color=BLUE, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, 0, 20, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("第一阶段调研：结构、用途、工作模式、使用场景与痛点")
    set_run_font(r, size=15, color="385723", bold=False)
    add_figure(doc, IMG / "dec89ab12b0a0a2ca695d7650f935722d8b915961c9bf3c48ee2835702333032.png", 5.35,
               "图 1  光纤端面研磨设备示意（来源：教师 PPT）")
    p = doc.add_paragraph()
    set_paragraph_format(p, 20, 4, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("调研范围：光纤连接器及精密光纤部件的端面研磨/抛光设备")
    set_run_font(r, size=10.5, color=GREY)
    p = doc.add_paragraph()
    set_paragraph_format(p, 0, 0, 1.0, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("资料依据：教师《研磨机项目介绍》PPT + 公开行业/技术资料；编制日期：2026-07-13")
    set_run_font(r, size=9.4, color=GREY)
    doc.add_page_break()

    # Section 1
    add_heading(doc, "一、先给结论：本阶段需要建立什么认知", 1)
    add_para(doc, "本报告不是直接提出改造结构，而是先把设备对象、工艺变量、质量结果和失效风险连成一条线。后续选择“低成本、高效率”的改进点时，应优先选择能同时改善一致性、可追溯性或人工节拍的环节，而不是单独追求某一个更高的转速或更大的压力。")
    add_note_box(doc, "本项目的设备对象：", "教师 PPT 所述为光通信/光纤端面研磨机。它利用研磨膜（或磨料）、研磨垫与夹具之间的相对运动，对插入陶瓷插芯等部件中的光纤端面进行分级研磨和抛光，目标是得到合格的端面几何与低缺陷表面。", "EAF2F8")
    add_heading(doc, "1.1 研究边界：FBT 背景与研磨机对象要区分", 2)
    add_para(doc, "FBT（Fused Biconical Taper，熔融拉锥）是两根或多根光纤在加热、熔融与同步拉伸时形成耦合区的器件制造工艺，常用于制作耦合器/分路器。其核心变量是加热、拉伸和在线光功率监测；而本报告的研磨机核心变量是压力、轨迹、速度、时间、磨料与清洗。两者同属光通信制造背景，但不是同一台设备、也不是同一工序。")
    add_note_box(doc, "对后续工作的提醒：", "若实际机台确实服务于某一 FBT 产品线，应在现场确认“研磨对象到底是连接器端面、陶瓷插芯、裸纤端面还是其他零件”。本报告先按 PPT 明确描述的端面研磨设备展开，避免把 FBT 熔融拉锥设备的工艺问题误当成研磨机问题。", "FFF4CE")
    add_heading(doc, "1.2 研磨机的工程目标", 2)
    add_para(doc, "光纤端面不是“磨得亮”就足够。它需要在微观缺陷、端面几何、光学性能和批量稳定性之间同时达标。单模连接器通常还要通过显微镜/干涉仪检查，以保证端面曲率、顶点偏移、光纤高度和表面缺陷处在可接受范围。")
    add_matrix_table(doc,
        ["结果层", "典型观察量", "为什么与研磨机相关"],
        [
            ["表面质量", "划痕、崩边、麻点、颗粒/液体残留", "反映磨料粒度、清洁度、局部接触与耗材状态"],
            ["端面几何", "曲率半径、顶点偏移、光纤高度（纤高）", "反映压力分布、软硬垫选择、夹具定位和轨迹"],
            ["光学结果", "插入损耗 IL、回波损耗 RL", "端面接触、反射与散射问题最终会传到链路性能"],
            ["制造结果", "良率、节拍、返工率、可追溯性", "决定改造是否真的有性价比"],
        ], [2100, 2700, 4560])
    add_caption(doc, "表 1  从端面到制造的四层评价框架（综合教师 PPT 与公开技术资料整理）")
    add_figure(doc, structure, 6.10, "图 2  结构—过程—质量关联图（自绘）")

    # Section 2
    add_heading(doc, "二、设备结构与类型：关键不是“有无电机”，而是如何形成稳定接触", 1)
    add_heading(doc, "2.1 基本组成", 2)
    add_para(doc, "教师 PPT 点出了电机、行星齿轮和固定件等核心部件。为了服务后续改造，建议将整机按功能拆为六个模块：动力单元、传动/轨迹生成单元、研磨承载单元、加载单元、夹具定位单元和控制/安全单元。这样每个痛点都能落到可验证的模块上。")
    add_bullet(doc, "动力与传动：电机提供转速；齿轮、偏心/行星机构或导轨将转速转换成研磨所需的相对轨迹。")
    add_bullet(doc, "研磨承载：研磨盘、玻璃/金属基板、橡胶或其他弹性垫、研磨膜与磨料/润滑液共同形成加工界面。")
    add_bullet(doc, "加载与夹具：砝码、弹簧或气缸向装有连接器的夹具施加法向力；夹具还决定孔位、角度和端面共面性。")
    add_bullet(doc, "控制与安全：时间、转速、压力（或气压）设定，急停、状态显示、护罩和液体管理。老设备往往只具备前几项的开环设定。")
    add_heading(doc, "2.2 按加载方式分型：固定/砝码加载与气动加载", 2)
    add_figure(doc, IMG / "e1667b84f903d7f20bc1e145f25eede7c5aba6ef6faec0f70fbb2c42fe76160e.jpg", 3.65,
               "图 3  传统砝码式加载设备：通过中心砝码施加压力（来源：教师 PPT）")
    add_matrix_table(doc,
        ["类别", "工作特点", "优势", "局限/后续关注点"],
        [
            ["固定/砝码加载", "以砝码或固定机构提供近似恒定的名义载荷", "结构直观、成本低、易维护；在橡胶垫等弹性系统中对小误差有一定容忍度", "调节离散；实际端面受力难直接测得；载荷会受装夹、摩擦、连接器数量与垫面状态影响"],
            ["气动加载", "用气缸/调压回路提供可设定压力，可配合多工位控制", "连续可调；便于程序化；更容易引入传感器和闭环补偿", "需要气路、密封与标定；“气压稳定”不自动等于“端面接触力稳定”"],
        ], [1450, 2650, 2450, 2810])
    add_caption(doc, "表 2  两类加载方式的工程比较")
    add_figure(doc, IMG / "e28671dbfc7da1933a6fc12f61154eb6abc4f44bc362dd641b92443e27a1fe80.jpg", 3.9,
               "图 4  气动加载型设备，面板可显示压力、转速和时间（来源：教师 PPT）")
    add_para(doc, "重要判断：后续不应只比较“砝码还是气缸”。真正要测的是各工位的有效接触力、其随时间的波动，以及不同装载数量下的端面结果。这正是“可变压力改造”有价值但也需要谨慎验证的原因。", bold_prefix="重要判断：")

    # Section 3
    add_heading(doc, "三、工作模式：分级研磨、加载方式与轨迹共同塑造端面", 1)
    add_heading(doc, "3.1 典型工艺节拍", 2)
    add_para(doc, "常见流程不是一次研磨到底，而是先去除余量、再修正端面几何、最后降低表面粗糙度；每一道之间要换用更细的研磨膜/磨料，并控制清洗、干燥和检验。公开行业资料常以粗研—细研—终抛的分级过程描述单模连接器端面加工。")
    add_figure(doc, process, 6.15, "图 5  分级研磨流程及其失控点（自绘）")
    add_heading(doc, "3.2 为什么压力、速度、时间和轨迹是主变量", 2)
    add_para(doc, "作为一阶工程近似，可把局部材料去除率写为 MRR ≈ k·p·v：其中 p 为局部接触压力、v 为相对速度，k 汇集磨料、垫面、液体、材料等条件。这不是对实际端面加工的完整预测模型，但足以说明一个关键事实：名义压力或盘转速相同，并不代表每个位置的材料去除相同。")
    add_note_box(doc, "由此得到的改造逻辑：", "要提高一致性，就应关注 p 和 v 在时间与空间上的分布，而不仅是控制面板上的单一设定值；清洗状态会改变 k，所以清洗并不是“附属步骤”。", "E2F0D9")
    add_heading(doc, "3.3 轨迹：8 字轨迹与行星轨迹", 2)
    add_para(doc, "教师 PPT 给出 8 字型和行星型两类运动。它们的共同目的，是让夹具/工件在研磨面上获得更充分、重复性更好的覆盖，避免长期沿同一圆环滑动而使研磨膜或研磨垫形成局部磨损。行星传动的速比、齿轮间隙和转速配合会直接改变轨迹密度。")
    add_figure(doc, IMG / "e2bc575d6aeb61f37a63f18acc9c2af1f6d11969cf4b16273d33225ed389e9fe.png", 4.55,
               "图 6  由传动机构生成的 8 字形轨迹示意（来源：教师 PPT）")
    add_figure(doc, IMG / "1667a5e4ddda1d1061ec99ba33157c4df091e33df33a20110707ffd7a4dfbce8.png", 3.65,
               "图 7  不同转速配合下的行星类轨迹覆盖示例（来源：教师 PPT）")
    add_heading(doc, "3.4 端面形态与用途", 2)
    add_para(doc, "连接器端面可加工为 PC/UPC 类凸球面物理接触，或加工为 APC 类带角度接触。凸面和角度设计的目的都是降低端面反射、改善连接时的有效接触；不同端面类型对夹具角度、垫面、压力与工艺配方的敏感程度不同。")

    # Section 4
    add_heading(doc, "四、用途、使用场景与技术背景", 1)
    add_heading(doc, "4.1 主要使用场景", 2)
    add_matrix_table(doc,
        ["场景", "研磨对象/任务", "最关心的能力", "与本项目的关联"],
        [
            ["连接器批量制造", "SC、LC、FC 等单芯连接器端面", "批间一致性、良率、工艺配方与可追溯性", "是常见基础场景；适合研究压力和清洗闭环"],
            ["高密度阵列连接", "MPO 等多芯插芯/阵列端面", "各纤维共面性、全端面清洁度、夹具精度", "多工位加载和清洗更敏感，缺陷放大效应更明显"],
            ["返修与实验室加工", "轻微划伤、端面异常的返修；小批量开发", "快速换型、低成本、操作可重复", "适合验证模块化夹具与半自动清洗的性价比"],
            ["光通信器件配套", "器件尾纤、封装后的连接界面", "低回波、低插损、洁净度", "与 FBT 等器件产品线相邻，但需确认实际研磨对象"],
        ], [1500, 2600, 2700, 2560])
    add_caption(doc, "表 3  典型场景及其差异化关注点")
    add_heading(doc, "4.2 为什么“端面微小缺陷”会成为链路问题", 2)
    add_para(doc, "单模光纤纤芯尺度很小，空气中的颗粒、研磨残渣和指纹油污都可能成为显著扰动。公开行业指南指出，脏污会造成连接损耗和反射升高；制造阶段常使用视频显微镜检查划痕、污染和崩边，并可使用干涉仪检查端面几何。")
    add_figure(doc, IMG / "01ffc883c04a0ba9c164832fc84861ed304d782be7ee157b72584fb0f1cbc127.png", 3.35,
               "图 8  清洗不足/残留相关的表面异常示意（来源：教师 PPT；原图未标注具体缺陷类型）")
    add_heading(doc, "4.3 设备能力的演进方向", 2)
    add_para(doc, "从教师 PPT 中的 OFL-12 等传统设备，到带压力/转速显示、可编程轨迹和多工位夹具的设备，能力演进大致沿三条线展开：加载从名义恒定走向可调与补偿；运动从单一轨迹走向覆盖可控；人工作业从“操作员记忆流程”走向配方、清洗、检验和数据记录的闭环。")
    add_figure(doc, IMG / "18fdfaab0c4962b082116692a4b36dc285a2dc58fab2caf0bbee041a5293e486.png", 5.65,
               "图 9  具有多工位、自动执行机构与研磨膜切换能力的设备示例（来源：教师 PPT）")

    # Section 5
    add_heading(doc, "五、教师 PPT 已点出的两项核心痛点", 1)
    add_heading(doc, "5.1 痛点 A：研磨过程自动化不足", 2)
    add_para(doc, "PPT 明确指出“光纤研磨的自动化”是现有设备痛点。这里的自动化不应狭义理解为“加一只机械臂”，而是应覆盖上下料、夹具定位、配方调用、压力/转速执行、研磨膜切换、清洗、检验、结果记录等连续步骤。若其中任何一步依赖人工记忆或人工搬运，就会在节拍和一致性上留下波动源。")
    add_bullet(doc, "直接后果：人工工时占比高；换型/换盘容易漏步骤；不同操作者的手法和等待时间不同。")
    add_bullet(doc, "质量后果：装夹偏心、参数误设、未清洗即进入下一道次，会转化为端面几何差异或缺陷。")
    add_bullet(doc, "后续验证：记录一批产品每一步的人工参与时间、等待时间、返工原因；先找“低自动化成本但高频发生”的步骤。")
    add_heading(doc, "5.2 痛点 B：研磨后的清洗与切换存在污染风险", 2)
    add_para(doc, "PPT 的第二条主线是“光纤研磨的清洗”。在多粒度分级研磨中，残留的粗颗粒会在后续细研/终抛阶段重新引入划痕；夹具、研磨膜、清洗液、空气粉尘和转运接触都会形成交叉污染通道。清洗不足还会干扰显微检查，使缺陷来源更加难以判断。")
    add_note_box(doc, "本质不是“要不要洗”，而是“能否稳定地洗干净并证明洗干净”：", "后续应把清洗理解为可量化工序，例如清洗时长、喷淋/擦拭方式、液体状态、干燥时间、检查结果和夹具清洁状态。", "FFF4CE")

    # Section 6
    add_heading(doc, "六、基于结构与过程新增的痛点（作为后续加分方向）", 1)
    add_para(doc, "以下各项是根据教师 PPT 中的加载方式、行星传动、轨迹和清洗环节作出的工程推断，尚不是对某一具体机台的故障结论。它们需要通过现场观察、参数记录和端面检验数据进一步证实。")
    add_figure(doc, pain_map, 6.15, "图 10  痛点地图：从加载、运动、耗材、清洗到信息闭环（自绘）")
    add_matrix_table(doc,
        ["新增痛点", "形成机理", "可能表现", "现场可快速验证的数据"],
        [
            ["有效压力不可见", "砝码/气压是名义输入，装夹高度、摩擦、垫面压缩与装载数量会改变端面实际接触力", "纤高/曲率离散、同批工位差", "各工位力值或位移；不同装载数下的端面结果"],
            ["压力分布不均", "中心加载、夹具平面度和孔位公差叠加，可能造成多芯/多工位受力不同", "边缘孔与中心孔质量差；局部过磨/欠磨", "按孔位统计干涉图、缺陷率和返工率"],
            ["轨迹与盘垫磨损耦合", "齿轮间隙、转速配合、盘面局部磨损改变相对速度/覆盖密度", "环状痕迹、批次漂移、耗材利用率低", "轨迹视频；盘垫分区磨损；电机电流/转速波动"],
            ["磨料串带与液体残留", "换膜、换夹具、清洗、干燥依赖人工且缺少互锁", "终抛仍有粗划痕；污染反复出现", "工序间颗粒/残液检查；清洗前后显微图"],
            ["过程数据断链", "设备只显示设定值，不记录实际压力、速度、时间、耗材批次与检验结果", "缺陷只能靠经验猜测；改进效果不可量化", "建立最小数据表：机台、配方、耗材、操作者、检验、返工"],
        ], [1500, 2860, 2460, 2540])
    add_caption(doc, "表 4  可验证的新痛点假设与建议数据")

    # Section 7
    add_heading(doc, "七、为后续“高性价比方案筛选”预留的决策框架", 1)
    add_para(doc, "本阶段不把方案定死，但已可以形成优先级。优先级应由四件事共同决定：对质量结果的影响强度、发生频率、改装成本/停机风险、是否能用数据验证。依据教师 PPT 的改造切入点和上述推导，建议优先进入下一阶段细化的有两条方案链。")
    add_matrix_table(doc,
        ["候选方案链", "为什么优先", "低成本起点（下一阶段再细化）", "核心评价指标"],
        [
            ["① 可变压力与有效力一致性", "直接对应老师提出的“低成本改为压力可变”；同时影响端面几何、重复性和不同装载量下的一致性", "在既有加载机构上做可调弹簧/气动模块、压力或位移测量、标定工装；先做开环分档，再判断是否需要闭环", "工位间力差、纤高/曲率分布、良率、改装成本、维护频次"],
            ["② 清洗—换盘半自动化", "直接对应老师提出的“清洗和更换研磨盘”；高频、易标准化，通常能同时改善节拍和污染风险", "快速定位盘/夹具、定量喷淋/吸排液、简易干燥、工序互锁与清洁点检；不必一开始上完整产线", "单件节拍、人工工时、清洗后缺陷率、磨料串带率、耗材成本"],
            ["③ 过程记录与最小闭环（支撑项）", "成本通常低，却能让前两条方案的效果可量化；也能帮助定位痛点", "记录实际/设定压力、速度、时间、耗材批次、清洗状态与显微/干涉结果", "数据完整率、缺陷可追溯率、试验次数与改善前后对比"],
        ], [1900, 2560, 2910, 1990])
    add_caption(doc, "表 5  面向下一阶段的初步筛选，不等同于最终方案定案")
    add_heading(doc, "7.1 下一步调研/现场确认清单", 2)
    add_number(doc, "确认真实加工对象、连接器/夹具型号、单次装载数量、研磨垫/研磨膜类型和现行工艺道次。")
    add_number(doc, "拍摄或测绘加载路径：砝码/气缸作用点、夹具支撑点、可改装空间、气源与电源条件。")
    add_number(doc, "抽取至少一批“配方—端面显微/干涉—IL/RL—返工”数据，先得到基线。")
    add_number(doc, "记录换盘、清洗、干燥、上下料所用时间及人工动作，找到节拍最长和污染风险最高的两步。")
    add_number(doc, "以小规模 A/B 试验比较改装前后：不只看均值，还要看离散性、返工率和维护负担。")
    add_note_box(doc, "阶段性结论：", "“可变压力/有效力一致性”与“清洗—换盘半自动化”是最适合在后续做 1—2 个高性价比改进方向深入比较的主线；过程数据记录是两条主线的低成本共同底座。", "E2F0D9")

    # References
    doc.add_page_break()
    add_heading(doc, "八、资料来源与使用说明", 1)
    add_para(doc, "图像使用说明：本报告中的设备、传动、轨迹和端面异常照片均取自教师提供的《研磨机项目介绍》PPT；图 2、图 5、图 10 为本报告根据调研内容绘制。外部资料用于校核技术背景、工艺流程与检验逻辑，访问日期为 2026-07-13。")
    sources = [
        ("[1] 教师资料：《研磨机项目介绍》PPT，项目目录内文件。", None),
        ("[2] FOA, Singlemode Fiber Optic Connector Termination：单模连接器的分级研磨、软垫、金刚石研磨膜、检查与干涉测量。", "https://www.thefoa.org/tech/ref/termination/sm.html"),
        ("[3] FOA, Inspection and Cleaning of Fiber Optic Connectors：端面污染、显微检查、视频显微镜与自动判定的工程背景。", "https://www.thefoa.org/tech/ref/testing/test/scope.html"),
        ("[4] Domaille Engineering, APM-HDC-5400 Fiber Optic Polishing Machine：自动压力调整、双向盘与设备能力参考。", "https://www.domailleengineering.com/fiber-optic-polishing-machines/apm-hdc-5400/"),
        ("[5] Newport, Fiber Optics: How Fused Fiber Optic Couplers Work：FBT 熔融拉锥工艺及其在线功率监测背景。", "https://www.newport.com/medias/sys_master/images/images/h86/hb2/8797287088158/Tech-Note-26-How-Fused-Fiber-Optic-Couplers-Work.pdf"),
        ("[6] Wang, J. et al., Design and analysis on kinematics of the lap-polisher with planet movement for optical fiber end-face, Int. J. Adv. Manuf. Technol., 2010：行星运动、轨迹与材料去除分布的研究线索。", "https://doi.org/10.1007/s00170-010-2553-2"),
        ("[7] Preston 关系的工程背景：材料去除率受局部压力与相对速度共同影响；本报告仅将其作为一阶理解框架。", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7602603/"),
    ]
    for text, url in sources:
        p = doc.add_paragraph()
        set_paragraph_format(p, 0, 5, 1.18)
        p.paragraph_format.left_indent = Inches(0.05)
        p.paragraph_format.first_line_indent = Inches(0)
        r = p.add_run(text)
        set_run_font(r, size=9.6, color=TEXT)
        if url:
            p.add_run("  ")
            add_hyperlink(p, "访问链接", url)
    add_heading(doc, "附：阅读本报告时的三条判断准则", 2)
    add_bullet(doc, "把“压力”理解为接触界面的有效力与其分布，而不是仅看砝码重量或气压表数字。")
    add_bullet(doc, "把“清洗”理解为一种工艺控制与检验环节，而不是研磨结束后的附属动作。")
    add_bullet(doc, "把“自动化”理解为可重复的流程闭环；低成本的传感、互锁、定位和记录往往比一次性大改设备更适合先做验证。")

    doc.core_properties.title = "光通信研磨机第一阶段调研"
    doc.core_properties.subject = "结构、用途、工作模式、使用场景、技术背景与痛点"
    doc.core_properties.author = "2026 暑期实习项目"
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()

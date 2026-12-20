from copy import deepcopy
from pathlib import Path
import re
import subprocess
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph


work = Path(__file__).resolve().parent
report = work.parent / "实验报告"
template_path = Path(sys.argv[1])
output = report / "光谱技术工程实训报告_新版模板.docx"
source = (report / "main.tex").read_text(encoding="utf-8")
template = Document(template_path)
headings = [p for p in template.paragraphs if p.text.strip()]
assert len(headings) == 31
numbers = (2, 3, 4, 5, 7)
old_sections = ("实验目的", "实验仪器", "实验原理", "实验步骤", "实验结果及其分析")
ref_numbers = {}
for label, number in re.findall(
    r"\\newlabel\{((?:fig|tab|eq):[^}]+)\}\{\{(\d-\d+[a-z]?)\}",
    (report / "光谱实训实验报告.aux").read_text(encoding="utf-8"),
):
    index, item = number.split("-")
    ref_numbers[label] = f"{numbers[int(index) - 1]}-{item}"

unit_pattern = re.compile(r"\\unit\{((?:[^{}]|\{[^{}]*\})*)\}")
figures = {}
equation_count = 0


def math_units(value):
    def format_unit(match):
        unit = match[1]
        if unit == r"\Omega":
            return r"\,\Omega"
        if unit == "K^{-1}":
            return r"\,\text{K}^{-1}"
        return r"\,\text{" + unit + "}"

    return unit_pattern.sub(format_unit, value)


def figure_marker(label, caption, images):
    marker = f"FIGUREMARK{len(figures) + 1:02}"
    figures[marker] = images
    return f"\n\n{marker}\n\n图{ref_numbers[label]}　{caption}\n\n"


def convert_block(body, station, first_equation):
    def formula(match):
        nonlocal first_equation
        global equation_count
        first_equation += 1
        equation_count += 1
        math = re.sub(r"\\label\{[^}]+\}", "", match[1]).strip()
        if math.startswith(r"\begin{aligned}"):
            math = math.replace("{aligned}", "{gathered}").replace("&", "")
        return (
            "\n\n" + r"\[" + math_units(math)
            + rf"\qquad\text{{({station}-{first_equation})}}" + r"\]" + "\n\n"
        )

    def figure_pair(match):
        pairs = re.findall(
            r"\\includegraphics\[[^]]+\]\{([^}]+)\}\s*"
            r"\\caption\{([^}]+)\}\\label\{[^}]+\}", match[1]
        )
        names = re.findall(r"\\caption\{([^}]+)\}\\label\{([^}]+)\}", match[1])
        assert len(pairs) == 2 and len(names) == 3
        caption, label = names[-1]
        return figure_marker(label, caption, pairs)

    def numbered_steps(match):
        steps = re.findall(r"^\\item\s+(.+)$", match[1], re.M)
        assert len(steps) == match[1].count(r"\item")
        return "\n\n".join(f"（{index}）{step}" for index, step in enumerate(steps, 1))

    body = re.sub(r"\\begin\{equation\}(.*?)\\end\{equation\}", formula, body, flags=re.S)
    body = re.sub(r"\$([^$]+)\$", lambda m: "$" + math_units(m[1]) + "$", body)
    body = unit_pattern.sub(lambda m: " " + m[1].replace(r"\mu", "μ").replace(r"\Omega", "Ω").replace("μ ", "μ"), body)
    body = re.sub(r"\\eqref\{([^}]+)\}", lambda m: f"（{ref_numbers[m[1]]}）", body)
    body = re.sub(r"\\ref\{([^}]+)\}", lambda m: ref_numbers[m[1]], body)
    body = re.sub(
        r"\\begin\{figure\}\[H\](.*?)\\end\{figure\}", figure_pair, body, flags=re.S
    )
    body = re.sub(
        r"\\pic\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}",
        lambda m: figure_marker(m[4], m[3], [(str(Path(m[1]).with_suffix(".png")) if m[1].endswith(".pdf") else m[1], "")]),
        body,
    )
    body = body.replace(r"\,$^\circ$C", " °C")
    body = body.replace(r"$\mu$W/nm", "μW/nm").replace(r"$\mu$W", "μW")
    body = re.sub(
        r"\\centering\\caption\{([^}]+)\}\\label\{(tab:[^}]+)\}[^\n]*",
        lambda m: rf"\caption{{表{ref_numbers[m[2]]}　{m[1]}}}", body,
    )
    body = re.sub(r"\\makecell\{([^}]+)\}", lambda m: m[1].replace(r"\\", ""), body)
    body = re.sub(
        r"\\begin\{enumerate\}\[[^]]+\]\s*(.*?)\\end\{enumerate\}",
        numbered_steps, body, flags=re.S,
    )
    body = re.sub(r"^\\(?:Needspace\{[^}]+\}|clearpage|setlength\{[^}]+\}\{[^}]+\})\s*$", "", body, flags=re.M)
    body = body.replace(r"\subsection{思考题}", r"\subsubsection{思考题}")
    body = re.sub(r"^\\subsubsection\{([^\n]+)\}$", r"SUBHEADMARK \1", body, flags=re.M)
    body = re.sub(r"^(SUBHEADMARK .+)$\n", r"\1\n\n", body, flags=re.M)
    return body.strip(), first_equation


chapter_blocks = re.split(r"^\\section\{[^\n]+\}\n", source, flags=re.M)[1:]
assert len(chapter_blocks) == len(numbers)
stage_parts = [r"\begin{document}", "HEADINGMARK00"]
for index, station, block in zip(range(len(numbers)), numbers, chapter_blocks):
    block = block.replace(r"\end{document}", "")
    parts = re.split(r"^\\subsection\{((?!思考题)[^}\n]+)\}\n", block, flags=re.M)
    section_parts = dict(zip(parts[1::2], parts[2::2]))
    assert set(section_parts) == set(old_sections)
    stage_parts.append(f"HEADINGMARK{index * 6 + 1:02}")
    station_eq = 0
    for slot, name in enumerate(old_sections, 2):
        stage_parts.append(f"HEADINGMARK{index * 6 + slot:02}")
        converted, station_eq = convert_block(section_parts[name], station, station_eq)
        stage_parts.append(converted)
stage_parts.append(r"\end{document}")

staged_tex = work / "新版模板_正文转换.tex"
staged_docx = work / "新版模板_正文转换.docx"
staged_tex.write_text("\n\n".join(stage_parts), encoding="utf-8")
subprocess.run(["pandoc", str(staged_tex), "-f", "latex", "-t", "docx", "-o", str(staged_docx)], check=True)
staged = Document(staged_docx)


def style_body(paragraph, *, indented=True):
    paragraph.style = target.styles["Normal"]
    fmt = paragraph.paragraph_format
    fmt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    fmt.first_line_indent = Pt(22 if indented else 0)
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(4)
    fmt.line_spacing = 1.32
    fmt.widow_control = True
    snap = OxmlElement("w:snapToGrid")
    snap.set(qn("w:val"), "0")
    paragraph._p.get_or_add_pPr().insert_element_before(
        snap, "w:spacing", "w:ind", "w:jc", "w:rPr"
    )


def center(paragraph):
    style_body(paragraph, indented=False)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER


def size_run(run, size, bold=False):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    fonts = run._element.get_or_add_rPr().rFonts
    fonts.set(qn("w:eastAsia"), "宋体")


def insert_figure(items):
    def add_photo(figure, filename, width):
        center(figure)
        figure.paragraph_format.keep_with_next = True
        figure.paragraph_format.space_after = Pt(2)
        shape = figure.add_run().add_picture(str(report / "figures" / filename), width=Inches(width))
        shape._inline.docPr.set("descr", filename)

    if len(items) == 1:
        filename, _ = items[0]
        width = 5.15 if filename.endswith(".jpg") else 5.55
        add_photo(target.add_paragraph(), filename, width)
        return
    table = target.add_table(rows=1, cols=len(items))
    table.style = "Normal Table"
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    for panel, column, cell, (filename, label) in zip("ab", table.columns, table.rows[0].cells, items):
        column.width = cell.width = Inches(2.82)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.BOTTOM
        add_photo(cell.paragraphs[0], filename, 2.62)
        label_paragraph = cell.add_paragraph()
        center(label_paragraph)
        label_paragraph.paragraph_format.keep_with_next = True
        label_paragraph.paragraph_format.space_after = Pt(2)
        size_run(label_paragraph.add_run(f"（{panel}）{label}"), 10)


def place_table(xml):
    target._element.body.sectPr.addprevious(xml)
    table = Table(xml, target._body)
    table.style = "Normal Table"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    grid_widths = []
    for col_index in range(len(table.columns)):
        max_chars = max(len(row.cells[col_index].text) for row in table.rows)
        grid_widths.append(min(12, max(4, max_chars)))
    table_width = 5.63 if len(grid_widths) > 4 else (4.95 if max(grid_widths) > 7 else 4.25)
    widths = [Inches(table_width * weight / sum(grid_widths)) for weight in grid_widths]
    for column, width in zip(table.columns, widths):
        column.width = width
    props = table._tbl.tblPr
    native_caption = props.find(qn("w:tblCaption"))
    if native_caption is not None:
        props.remove(native_caption)
    preferred = props.find(qn("w:tblW"))
    preferred.set(qn("w:type"), "dxa")
    preferred.set(qn("w:w"), str(round(table_width * 1440)))
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        border = OxmlElement(f"w:{edge}")
        border.set(qn("w:val"), "single" if edge in ("top", "bottom") else "nil")
        border.set(qn("w:sz"), "8")
        border.set(qn("w:color"), "000000")
        borders.append(border)
    props.insert_element_before(borders, "w:tblLayout")
    for row_index, row in enumerate(table.rows):
        tr_props = row._tr.get_or_add_trPr()
        tr_props.append(OxmlElement("w:cantSplit"))
        if row_index == 0 and tr_props.find(qn("w:tblHeader")) is None:
            tr_props.append(OxmlElement("w:tblHeader"))
        for col_index, cell in enumerate(row.cells):
            cell.width = widths[col_index]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if row_index == 0:
                cell_borders = OxmlElement("w:tcBorders")
                bottom = OxmlElement("w:bottom")
                bottom.set(qn("w:val"), "single")
                bottom.set(qn("w:sz"), "4")
                cell_borders.append(bottom)
                cell._tc.get_or_add_tcPr().append(cell_borders)
            for p in cell.paragraphs:
                center(p)
                p.paragraph_format.keep_with_next = row_index < len(table.rows) - 1
                p.paragraph_format.line_spacing = 1.08
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(1.5)
                for run in p.runs:
                    size_run(run, 10, bold=row_index == 0)


target = template
body = target._element.body
heading_copies = [deepcopy(p._p) for p in headings]
for p in list(body):
    if p.tag != qn("w:sectPr"):
        body.remove(p)
target.core_properties.title = headings[0].text
target.core_properties.author = "叶哲昊"
normal = target.styles["Normal"]
normal.font.size = Pt(11)
normal.font.name = "Times New Roman"
normal._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "宋体")
last_paragraph = None
caption_waiting = None
for node in staged._element.body:
    if node.tag == qn("w:tbl"):
        if caption_waiting is not None:
            body.sectPr.addprevious(caption_waiting)
            caption = Paragraph(caption_waiting, target._body)
            center(caption)
            caption.paragraph_format.keep_with_next = True
            caption.paragraph_format.space_before = Pt(4)
            for run in caption.runs:
                size_run(run, 10.5)
            caption_waiting = None
        place_table(deepcopy(node))
        last_paragraph = None
        continue
    if node.tag != qn("w:p"):
        continue
    text = Paragraph(node, staged._body).text
    if text.startswith("HEADINGMARK"):
        i = int(text.removeprefix("HEADINGMARK"))
        xml = heading_copies[i]
        body.sectPr.addprevious(xml)
        p = Paragraph(xml, target._body)
        fmt = p.paragraph_format
        fmt.keep_with_next = True
        fmt.keep_together = True
        fmt.space_before = Pt(0 if i < 2 else (12 if i % 6 == 1 else 6))
        fmt.space_after = Pt(8 if i == 0 else 4)
        if i:
            level = OxmlElement("w:outlineLvl")
            level.set(qn("w:val"), "0" if i % 6 == 1 else "1")
            xml.get_or_add_pPr().insert_element_before(level, "w:rPr")
        last_paragraph = p
        continue
    if text in figures:
        insert_figure(figures[text])
        last_paragraph = None
        continue
    if re.match(r"^表\d-\d+　", text):
        if last_paragraph is not None:
            last_paragraph.paragraph_format.keep_with_next = True
        caption_waiting = deepcopy(node)
        continue
    xml = deepcopy(node)
    body.sectPr.addprevious(xml)
    p = Paragraph(xml, target._body)
    style_body(p)
    if text.startswith("SUBHEADMARK "):
        p.clear()
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before = Pt(5)
        size_run(p.add_run(text.removeprefix("SUBHEADMARK ")), 11, bold=True)
    elif re.match(r"^图\d-\d+　", text):
        center(p)
        for run in p.runs:
            size_run(run, 10.5)
    elif node.xpath("./m:oMathPara"):
        center(p)
        p.paragraph_format.keep_together = True
        if last_paragraph is not None:
            last_paragraph.paragraph_format.keep_with_next = True
    elif re.match(r"^（\d+）", text):
        p.paragraph_format.first_line_indent = Pt(-22)
        p.paragraph_format.left_indent = Pt(22)
    last_paragraph = p

assert caption_waiting is None
data_tables = [table for table in target.tables if len(table.rows) > 1]
assert len(data_tables) == 8
assert len(figures) == 8 and len(target.inline_shapes) == 10
assert len(body.xpath(".//m:oMathPara")) == equation_count
target.save(output)
print(f"{len(data_tables)} data tables, {len(target.inline_shapes)} images, {equation_count} display equations")

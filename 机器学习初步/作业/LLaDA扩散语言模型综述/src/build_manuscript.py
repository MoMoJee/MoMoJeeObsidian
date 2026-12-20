"""从 review_source.md 生成带编号的 Markdown 主稿与 XeLaTeX 源文件。

源文件用 [@key] 标记引用，脚本按首次出现顺序编号，保证 Markdown 与 PDF 的
引用编号一致。表格固定按四列生成，图件使用 ../figures/ 相对路径。
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "manuscript" / "review_source.md"
OUT_MD = ROOT / "manuscript" / "review_draft.md"
OUT_TEX = ROOT / "manuscript" / "review.tex"

CITE_RE = re.compile(r"\[@([a-zA-Z0-9_]+(?:\s*;\s*@[a-zA-Z0-9_]+)*)\]")


class Numbering:
    def __init__(self):
        self.order: list[str] = []

    def num(self, key: str) -> int:
        if key not in self.order:
            self.order.append(key)
        return self.order.index(key) + 1


def protect_math(text: str):
    store = []

    def repl(m):
        store.append(m.group(0))
        return f"\x00M{len(store)-1}\x00"

    text = re.sub(r"\$\$.*?\$\$", repl, text, flags=re.S)
    text = re.sub(r"\$[^$\n]+\$", repl, text)
    return text, store


def restore_math(text: str, store):
    return re.sub(r"\x00M(\d+)\x00", lambda m: store[int(m.group(1))], text)


def citations(text: str, numbering: Numbering, mode: str) -> str:
    def repl(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        nums = [numbering.num(k) for k in keys]
        if mode == "md":
            return "[" + ",".join(str(n) for n in nums) + "]"
        return "\\citep{" + ",".join(keys) + "}"

    return CITE_RE.sub(repl, text)


def inline(text: str, numbering: Numbering, mode: str, figs=24) -> str:
    text, math = protect_math(text)
    text = citations(text, numbering, mode)
    text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}" if mode == "tex" else r"**\1**", text)
    text = restore_math(text, math)
    if mode == "tex":
        text = text.replace("%", "\\%")
        text = text.replace("&", "\\&")
        text = text.replace("#", "\\#")
        text = re.sub(r"图\s*(\d+)", lambda m: f"图~\\ref{{fig:{m.group(1)}}}" if int(m.group(1)) <= figs else m.group(0), text)
        text = text.replace("表 1", "表~\\ref{tab:1}")
        text = text.replace("式 (1)", "式~\\eqref{eq:loss}")
    return text


def parse_table(lines, start):
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    caption = ""
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("表 1"):
        caption = lines[i].strip()
        i += 1
    return rows, caption, i


def emit_table(rows, caption, numbering, mode):
    header = rows[0]
    body = [r for r in rows[2:]]
    if mode == "md":
        out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
        out += ["| " + " | ".join(r) + " |" for r in body]
        out.append("")
        if caption:
            out.append(caption)
        return "\n".join(out)

    widths = [3.1, 2.9, 4.2, 3.8]
    spec = "".join(f">{{\\raggedright\\arraybackslash}}p{{{w}cm}}" for w in widths)
    caption_text = re.sub(r"^表\s*1\s*[：:]\s*", "", caption) if caption else ""
    out = [
        "\\begin{table}[htbp]",
        "\\zihao{5}",
        "\\centering",
        "\\small",
        f"\\caption{{{inline(caption_text, numbering, mode)}}}",
        "\\label{tab:1}",
        "\\setlength{\\tabcolsep}{3pt}",
        f"\\begin{{tabular}}{{@{{}}{spec}@{{}}}}",
        "\\toprule",
        " & ".join(header) + " \\\\",
        "\\midrule",
    ]
    for r in body:
        out.append(" & ".join(inline(c, numbering, mode) for c in r) + " \\\\")
    out += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(out)


def emit_figure(alt, path, width, idx, numbering, mode):
    if mode == "md":
        return f"![{alt}]({path})\n\n图 {idx}：{alt}"
    caption = inline(alt, numbering, mode)
    return "\n".join(
        [
            "\\begin{figure}[H]",
            "\\centering",
            f"\\includegraphics[width={width}\\textwidth]{{{path}}}",
            f"\\caption{{{caption}}}",
            f"\\label{{fig:{idx}}}",
            "\\end{figure}",
        ]
    )


def load_bib(path: Path):
    text = path.read_text(encoding="utf-8")
    out = {}
    for block in re.split(r"\n(?=@)", text):
        m = re.match(r"@(\w+)\{([^,]+),", block)
        if not m:
            continue
        fields = dict(re.findall(r"(?m)^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", block))
        out[m.group(2)] = fields
    return out


def md_reference(key: str, fields: dict) -> str:
    authors = fields.get("author", "")
    authors = "; ".join(a.strip() for a in authors.split(" and "))
    title = re.sub(r"[{}]", "", fields.get("title", "")).replace("$x$", "x")
    venue = fields.get("booktitle") or fields.get("journal", "")
    year = fields.get("year", "")
    pages = fields.get("pages", "")
    tail = f", {pages}" if pages else ""
    return f"{authors}. {title}. {venue}{tail}, {year}."


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    numbering = Numbering()
    blocks = []  # (kind, payload)

    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("# "):
            blocks.append(("title", line[2:].strip()))
            i += 1
        elif line.startswith("## 摘要"):
            i += 1
            abstract = []
            keywords = ""
            while i < len(lines) and not lines[i].startswith("## "):
                if lines[i].startswith("**关键词**"):
                    keywords = lines[i].strip()
                elif lines[i].strip():
                    abstract.append(lines[i].strip())
                i += 1
            blocks.append(("abstract", "\n\n".join(abstract)))
            blocks.append(("keywords", keywords))
        elif line.startswith("## "):
            blocks.append(("section", line[3:].strip()))
            i += 1
        elif line.startswith("$$"):
            j = i + 1
            body = []
            while j < len(lines) and not lines[j].startswith("$$"):
                body.append(lines[j])
                j += 1
            blocks.append(("equation", "\n".join(body)))
            i = j + 1
        elif line.startswith("!["):
            m = re.match(r"!\[(.+?)\]\((.+?)\)(?:\{width=([0-9.]+)\})?", line)
            blocks.append(("figure", (m.group(1), m.group(2), m.group(3) or "0.90")))
            i += 1
        elif line.strip().startswith("|"):
            rows, caption, i = parse_table(lines, i)
            blocks.append(("table", (rows, caption)))
        else:
            para = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#|\$\$|!\[|\|)", lines[i]
            ):
                para.append(lines[i].strip())
                i += 1
            blocks.append(("para", " ".join(para)))

    md, tex = [], []
    title = next(b[1] for b in blocks if b[0] == "title")
    abstract = next(b[1] for b in blocks if b[0] == "abstract")
    keywords = next(b[1] for b in blocks if b[0] == "keywords")

    md += [f"# {title}", "", "## 摘要", "", inline(abstract, numbering, "md"), "", inline(keywords, numbering, "md"), ""]

    tex += [
        "\\documentclass[UTF8,a4paper,12pt,fontset=windows]{ctexart}",
        "\\usepackage[a4paper,top=2.54cm,bottom=2.54cm,left=3.0cm,right=3.0cm]{geometry}",
        "\\usepackage{setspace}",
        "\\usepackage{indentfirst}",
        "\\usepackage{booktabs}",
        "\\usepackage{array}",
        "\\usepackage{graphicx}",
        "\\usepackage{float}",
        "\\usepackage{amsmath}",
        "\\usepackage{amssymb}",
        "\\usepackage{caption}",
        "\\usepackage{titlesec}",
        "\\usepackage{hyperref}",
        "\\usepackage[super,sort&compress]{natbib}",
        "\\setmainfont{Times New Roman}",
        "\\setsansfont{Arial}",
        "\\setmonofont{Consolas}",
        "\\setCJKmainfont{SimSun}[BoldFont=SimHei,ItalicFont=KaiTi,BoldItalicFont=SimHei]",
        "\\setCJKsansfont{SimHei}[BoldFont=SimHei,ItalicFont=SimHei,BoldItalicFont=SimHei]",
        "\\setCJKmonofont{FangSong}[BoldFont=FangSong,ItalicFont=FangSong,BoldItalicFont=FangSong]",
        "\\hypersetup{colorlinks=true,linkcolor=black,citecolor=black,urlcolor=black}",
        "\\setlength{\\parindent}{2em}",
        "\\setlength{\\parskip}{0pt}",
        "\\setlength{\\emergencystretch}{1.5em}",
        "\\setstretch{1.5}",
        "\\pagestyle{plain}",
        "\\ctexset{section={format={\\heiti\\zihao{4}\\raggedright},beforeskip=18pt,afterskip=8pt}}",
        "\\DeclareCaptionFont{wuhao}{\\zihao{5}}",
        "\\captionsetup{font=wuhao,labelsep=quad,skip=6pt}",
        "\\renewcommand{\\arraystretch}{1.15}",
        "\\renewcommand{\\topfraction}{0.9}",
        "\\renewcommand{\\bottomfraction}{0.9}",
        "\\renewcommand{\\textfraction}{0.08}",
        "\\renewcommand{\\floatpagefraction}{0.7}",
        "",
        "\\begin{document}",
        "\\sloppy",
        "",
        "\\begin{center}",
        "{\\heiti\\zihao{-2} " + inline(title, numbering, "tex") + "\\par}",
        "\\vspace{10pt}",
        "{\\songti\\zihao{-4} 2026 年 10 月\\par}",
        "\\end{center}",
        "",
        "\\vspace{6pt}",
        "\\begin{center}",
        "{\\heiti\\zihao{4} 摘\\quad 要}",
        "\\end{center}",
        "",
        "\\begingroup",
        "\\zihao{-4}",
        "\\setlength{\\parindent}{2em}",
        inline(abstract, numbering, "tex"),
        "\\par\\vspace{6pt}",
        "{\\heiti 关键词：}" + inline(keywords.replace("**关键词**", "").strip(), numbering, "tex"),
        "\\endgroup",
        "",
    ]

    fig_no = 0
    eq_no = 0
    for kind, payload in blocks:
        if kind == "section":
            md += [f"## {payload}", ""]
            title_text = re.sub(r"^\d+\.?\s*", "", payload)
            tex += [f"\\section{{{inline(title_text, numbering, 'tex')}}}", ""]
        elif kind == "para":
            md += [inline(payload, numbering, "md"), ""]
            tex += [inline(payload, numbering, "tex"), ""]
        elif kind == "equation":
            eq_no += 1
            md += ["$$", payload, "$$", ""]
            label = "eq:loss" if "mathcal{L}" in payload else f"eq:{eq_no}"
            tex += ["\\begin{equation}", payload, f"\\label{{{label}}}", "\\end{equation}", ""]
        elif kind == "figure":
            fig_no += 1
            md += [emit_figure(payload[0], payload[1], payload[2], fig_no, numbering, "md"), ""]
            tex += [emit_figure(payload[0], payload[1], payload[2], fig_no, numbering, "tex"), ""]
        elif kind == "table":
            md += [emit_table(payload[0], payload[1], numbering, "md"), ""]
            tex += [emit_table(payload[0], payload[1], numbering, "tex"), ""]

    tex += [
        "\\bibliographystyle{unsrtnat}",
        "\\renewcommand{\\bibfont}{\\zihao{5}}",
        "\\zihao{5}",
        "\\setstretch{1.15}",
        "\\setlength{\\bibsep}{0pt}",
        "\\bibliography{references}",
        "",
        "\\end{document}",
    ]

    # 参考文献按首次出现顺序强制编号
    nocite = ",".join(numbering.order)
    insert_at = tex.index("\\begin{document}") + 1
    tex.insert(insert_at, f"\\nocite{{{nocite}}}")

    bib = load_bib(ROOT / "manuscript" / "references.bib")
    md += ["## 参考文献", ""]
    for idx, key in enumerate(numbering.order, start=1):
        md.append(f"[{idx}] {md_reference(key, bib[key])}")
    md.append("")

    OUT_MD.write_text("\n".join(md).rstrip() + "\n", encoding="utf-8", newline="\n")
    OUT_TEX.write_text("\n".join(tex).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"citations: {len(numbering.order)}")
    print("order:", ", ".join(numbering.order))


if __name__ == "__main__":
    main()

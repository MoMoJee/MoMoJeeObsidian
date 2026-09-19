#!/usr/bin/env python3
"""将“信息光学”目录中的讲义、习题、专题及其引用图片分类整理。"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from collections import defaultdict
from pathlib import Path


CATEGORIES = ("教学讲义", "习题", "专题")
CHAPTER_NAMES = {
    1: "第一章",
    2: "第二章",
    3: "第三章",
    4: "第四章",
    5: "第五章",
    6: "第六章",
    7: "第七章",
}
IMAGE_RE = re.compile(r"images[\\/]([^\)\]\s>]+)", re.IGNORECASE)
CHAPTER_RE = re.compile(r"^§([1-7])")


def category_for(stem: str) -> str:
    if stem.startswith("专题"):
        return "专题"
    if stem.startswith("习题") or stem.startswith("课堂综合练习题"):
        return "习题"
    return "教学讲义"


def document_target_dir(base: Path, stem: str) -> Path:
    category = category_for(stem)
    if category != "教学讲义":
        return base / category
    match = CHAPTER_RE.match(stem)
    if match is None:
        raise RuntimeError(f"无法从教学讲义文件名识别章节：{stem}")
    return base / category / CHAPTER_NAMES[int(match.group(1))]


def collect_documents(base: Path) -> tuple[list[Path], list[Path]]:
    markdown = list(base.glob("*.md"))
    pdfs = list(base.glob("*.pdf"))
    for category in CATEGORIES:
        markdown.extend((base / category).glob("**/*.md"))
        pdfs.extend((base / category).glob("**/*.pdf"))
    return markdown, pdfs


def unique_by_stem(paths: list[Path], kind: str) -> dict[str, Path]:
    grouped: dict[str, list[Path]] = defaultdict(list)
    for path in paths:
        grouped[path.stem].append(path)
    duplicates = {stem: items for stem, items in grouped.items() if len(items) > 1}
    if duplicates:
        details = "；".join(
            f"{stem}: {', '.join(str(item) for item in items)}"
            for stem, items in duplicates.items()
        )
        raise RuntimeError(f"发现重复的 {kind} 文件：{details}")
    return {stem: items[0] for stem, items in grouped.items()}


def find_image(base: Path, image_name: str) -> Path:
    candidates = [base / "images" / image_name]
    for category in CATEGORIES:
        candidates.extend((base / category).glob(f"**/images/{image_name}"))
    existing = [path for path in candidates if path.is_file()]
    if not existing:
        raise FileNotFoundError(f"引用图片不存在：{image_name}")
    if len(existing) > 1:
        raise RuntimeError(
            f"图片存在多个副本：{image_name} -> "
            + "，".join(str(path) for path in existing)
        )
    return existing[0]


def build_plan(base: Path) -> tuple[list[tuple[Path, Path]], int, int, int]:
    markdown, pdfs = collect_documents(base)
    md_by_stem = unique_by_stem(markdown, "Markdown")
    pdf_by_stem = unique_by_stem(pdfs, "PDF")

    missing_pdf = sorted(set(md_by_stem) - set(pdf_by_stem))
    missing_md = sorted(set(pdf_by_stem) - set(md_by_stem))
    if missing_pdf or missing_md:
        raise RuntimeError(
            "MD/PDF 未完全配对。"
            f"缺 PDF：{'、'.join(missing_pdf) or '无'}；"
            f"缺 MD：{'、'.join(missing_md) or '无'}"
        )

    moves: list[tuple[Path, Path]] = []
    image_destinations: dict[str, Path] = {}
    reference_occurrences = 0

    for stem, md_path in md_by_stem.items():
        target_dir = document_target_dir(base, stem)
        for source in (md_path, pdf_by_stem[stem]):
            destination = target_dir / source.name
            if source.resolve() != destination.resolve():
                moves.append((source, destination))

        content = md_path.read_text(encoding="utf-8-sig")
        for match in IMAGE_RE.finditer(content):
            reference_occurrences += 1
            image_name = match.group(1)
            image_destination = target_dir / "images" / image_name
            old_destination = image_destinations.get(image_name)
            if old_destination is not None and old_destination != image_destination:
                raise RuntimeError(f"图片被跨目录共用：{image_name}")
            image_destinations[image_name] = image_destination

    for image_name, destination in image_destinations.items():
        source = find_image(base, image_name)
        if source.resolve() != destination.resolve():
            moves.append((source, destination))

    destinations: set[Path] = set()
    for source, destination in moves:
        resolved_destination = destination.resolve()
        if resolved_destination in destinations:
            raise RuntimeError(f"多个源文件指向同一目的地：{destination}")
        destinations.add(resolved_destination)
        if destination.exists():
            raise FileExistsError(f"目的文件已存在，拒绝覆盖：{destination}")
        if base.resolve() not in resolved_destination.parents:
            raise RuntimeError(f"目的路径越出信息光学目录：{destination}")

    return moves, len(md_by_stem), len(pdf_by_stem), len(image_destinations)


def verify(base: Path) -> dict[str, object]:
    markdown, pdfs = collect_documents(base)
    broken: list[str] = []
    refs = 0
    for md_path in markdown:
        expected_dir = document_target_dir(base, md_path.stem)
        if md_path.parent != expected_dir:
            broken.append(f"分类错误：{md_path}")
        content = md_path.read_text(encoding="utf-8-sig")
        for match in IMAGE_RE.finditer(content):
            refs += 1
            image_path = md_path.parent / "images" / match.group(1)
            if not image_path.is_file():
                broken.append(f"图片引用失效：{md_path.name} -> {match.group(1)}")

    if broken:
        raise RuntimeError("整理后校验失败：\n" + "\n".join(broken))

    return {
        "Markdown": len(markdown),
        "PDF": len(pdfs),
        "有效图片引用": refs,
        "原 images 剩余未引用图片": len(list((base / "images").glob("*"))),
        "各分类": {
            category: {
                "Markdown": len(list((base / category).glob("*.md"))),
                "PDF": len(list((base / category).glob("*.pdf"))),
                "图片": len(list((base / category / "images").glob("*"))),
            }
            for category in CATEGORIES
        },
        "教学讲义各章": {
            chapter_name: {
                "Markdown": len(list((base / "教学讲义" / chapter_name).glob("*.md"))),
                "PDF": len(list((base / "教学讲义" / chapter_name).glob("*.pdf"))),
                "图片": len(list((base / "教学讲义" / chapter_name / "images").glob("*"))),
            }
            for chapter_name in CHAPTER_NAMES.values()
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "信息光学",
        help="信息光学目录（默认取仓库根目录下的“信息光学”）",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="实际执行移动；省略时只做预检并显示计划",
    )
    args = parser.parse_args()

    base = args.base.resolve()
    if not base.is_dir():
        raise NotADirectoryError(f"目录不存在：{base}")

    moves, md_count, pdf_count, image_count = build_plan(base)
    if args.apply:
        for category in ("习题", "专题"):
            (base / category / "images").mkdir(parents=True, exist_ok=True)
        for chapter_name in CHAPTER_NAMES.values():
            (base / "教学讲义" / chapter_name / "images").mkdir(
                parents=True, exist_ok=True
            )
        for source, destination in moves:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))
        obsolete_image_dir = base / "教学讲义" / "images"
        if obsolete_image_dir.is_dir() and not any(obsolete_image_dir.iterdir()):
            obsolete_image_dir.rmdir()

    result = {
        "模式": "执行" if args.apply else "预检",
        "计划移动": len(moves),
        "Markdown": md_count,
        "PDF": pdf_count,
        "被引用图片": image_count,
    }
    if args.apply:
        result["校验"] = verify(base)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

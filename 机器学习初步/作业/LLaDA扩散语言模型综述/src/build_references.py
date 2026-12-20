"""从候选文献库生成 review 使用的 references.bib（69 条）。

只取 src/refs.json 中列出的条目，重命名为短键，并统一会议名、年份与页码。
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_BIB = Path(r"D:\PROJECTS\LiteratureSearcher\候选算法\03_LLaDA\LLaDA-dLLM-综述参考文献.bib")
OUT = ROOT / "manuscript" / "references.bib"

VENUE = {
    "sohl2015": ("inproceedings", "Proceedings of the 32nd International Conference on Machine Learning", "2015", "2256--2265"),
    "ho2020": ("inproceedings", "Advances in Neural Information Processing Systems 33", "2020", ""),
    "song2021": ("inproceedings", "International Conference on Learning Representations", "2021", ""),
    "austin2021": ("inproceedings", "Advances in Neural Information Processing Systems 34", "2021", ""),
    "campbell2022": ("inproceedings", "Advances in Neural Information Processing Systems 35", "2022", ""),
    "li2022": ("inproceedings", "Advances in Neural Information Processing Systems 35", "2022", ""),
    "gong2023": ("inproceedings", "International Conference on Learning Representations", "2023", ""),
    "he2023": ("inproceedings", "Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics", "2023", "4521--4538"),
    "gao2024": ("inproceedings", "Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics", "2024", "4664--4683"),
    "lou2024": ("inproceedings", "Proceedings of the 41st International Conference on Machine Learning", "2024", ""),
    "sahoo2024": ("inproceedings", "Advances in Neural Information Processing Systems 37", "2024", ""),
    "shi2024": ("inproceedings", "Advances in Neural Information Processing Systems 37", "2024", ""),
    "ou2024": ("inproceedings", "International Conference on Learning Representations", "2025", ""),
    "amin2025": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "liang2025": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "haxholli2025": ("inproceedings", "International Conference on Learning Representations", "2025", ""),
    "feng2025": ("article", "arXiv preprint arXiv:2502.09622", "2025", ""),
    "jin2025": ("article", "arXiv preprint arXiv:2512.22630", "2025", ""),
    "survey2025": ("article", "arXiv preprint arXiv:2508.10875", "2025", ""),
    "nie2025": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "zhu2026vrpo": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", "11425--11460"),
    "zhu2025moe": ("article", "arXiv preprint arXiv:2509.24389", "2025", ""),
    "zhu2026moev2": ("article", "arXiv preprint arXiv:2608.03457", "2026", ""),
    "you2025v": ("article", "arXiv preprint arXiv:2505.16933", "2025", ""),
    "wan2026prune": ("article", "arXiv preprint arXiv:2601.20168", "2026", ""),
    "dong2025medv": ("article", "arXiv preprint arXiv:2508.01617", "2025", ""),
    "gu2026ui": ("article", "arXiv preprint arXiv:2609.13287", "2026", ""),
    "fan2026tts": ("article", "arXiv preprint arXiv:2603.26364", "2026", ""),
    "liu2026long": ("inproceedings", "Proceedings of the AAAI Conference on Artificial Intelligence", "2026", ""),
    "li2026arg": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", "7408--7421"),
    "yu2026dsl": ("article", "arXiv preprint arXiv:2606.01024", "2026", ""),
    "arriola2025block": ("inproceedings", "International Conference on Learning Representations", "2025", ""),
    "wu2025fast": ("article", "arXiv preprint arXiv:2505.22618", "2025", ""),
    "liu2026cache": ("article", "arXiv preprint arXiv:2506.06295", "2025", ""),
    "song2026sparse": ("article", "arXiv preprint", "2026", ""),
    "wu2026dynamic": ("inproceedings", "International Conference on Learning Representations", "2026", ""),
    "huang2026prophet": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2026", "2026", "3456--3479"),
    "ayoub2026support": ("article", "arXiv preprint arXiv:2606.04236", "2026", ""),
    "shu2026deferred": ("article", "arXiv preprint arXiv:2601.02076", "2026", ""),
    "zhou2026dos": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2026", "2026", "17404--17419"),
    "zhong2026parallel": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2026", "2026", "7178--7218"),
    "frkovic2026confidence": ("article", "arXiv preprint arXiv:2606.12232", "2026", ""),
    "wang2026xpred": ("article", "arXiv preprint arXiv:2606.29066", "2026", ""),
    "ling2026mdlmpe": ("article", "arXiv preprint arXiv:2608.03769", "2026", ""),
    "amin2026serving": ("article", "arXiv preprint arXiv:2608.23807", "2026", ""),
    "zhao2025d1": ("article", "arXiv preprint arXiv:2504.12216", "2025", ""),
    "kim2026aggrpo": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", "37175--37191"),
    "huang2025dcolt": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "kuang2026repara": ("article", "arXiv preprint arXiv:2610.18200", "2026", ""),
    "zhao2026slim": ("article", "arXiv preprint arXiv:2607.00208", "2026", ""),
    "yu2026introspective": ("article", "arXiv preprint arXiv:2604.11035", "2026", ""),
    "ye2025dream": ("article", "arXiv preprint arXiv:2508.15487", "2025", ""),
    "yang2025mmada": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "li2025lavida": ("inproceedings", "Advances in Neural Information Processing Systems 38", "2025", ""),
    "zhou2026diffa": ("inproceedings", "Proceedings of the AAAI Conference on Artificial Intelligence", "2026", ""),
    "sun2026perception": ("article", "arXiv preprint arXiv:2606.19534", "2026", ""),
    "wongso2026traj": ("article", "arXiv preprint arXiv:2605.10020", "2026", ""),
    "liu2026rec": ("article", "arXiv preprint arXiv:2607.21519", "2026", ""),
    "pei2025leaf": ("inproceedings", "Findings of the Association for Computational Linguistics: EMNLP 2025", "2025", "1076--1091"),
    "dat2025summ": ("inproceedings", "Findings of the Association for Computational Linguistics: NAACL 2025", "2025", "6293--6305"),
    "ma2026tst": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", "6736--6748"),
    "zhou2026dllm": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics: System Demonstrations", "2026", "78--88"),
    "lu2026bitter": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", "43997--44020"),
    "rulli2026sinks": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2026", "2026", "43244--43256"),
    "conzelmann2026collapse": ("article", "arXiv preprint arXiv:2605.06366", "2026", ""),
    "kumar2026classifier": ("article", "arXiv preprint arXiv:2608.14649", "2026", ""),
    "neyroud2025gcg": ("article", "arXiv preprint arXiv:2601.14266", "2025", ""),
    "bach2026jailbreak": ("article", "arXiv preprint arXiv:2609.30841", "2026", ""),
    "li2026paradox": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2026", "2026", "43179--43196"),
}

AUTHORS = {
    "fan2026tts": "Xiaoyu Fan and Huizhi Xie and Wei Zou and Yunzhi Chen",
    "wu2026dynamic": "Tianyi Wu and Xiaoxi Sun and Yanhua Jiao and Yulin Li and Yixin Chen and Yunhao Cao and Yiqi Hu and Zhuotao Tian",
    "song2026sparse": "Yuerong Song and Xiaoran Liu and Ruixiao Li and Zhigeng Liu and Zengfeng Huang and Qipeng Guo and Ziwei He and Xipeng Qiu",
    "ma2026tst": "Xinchen Ma and Gaole He and Yunshi Lan and Weining Qian",
    "lu2026bitter": "Qingyu Lu and Liang Ding and Kanjian Zhang and Jinxia Zhang and Dacheng Tao",
}

TITLE_FIX = {
    "fan2026tts": "LLaDA-TTS: Unifying Speech Synthesis and Zero-Shot Editing via Masked Diffusion Modeling",
}

ACRONYMS = [
    "LongLLaDA", "DSL-LLaDA", "Arg-LLaDA", "LLaDA-MoE", "LLaDA-MedV", "LLaDA-V",
    "LLaDA-UI", "LLaDA-TTS", "LLaDA", "Diffusion-LM", "DiffusionBERT", "DiffuSeq",
    "MDLMPE", "MDLM", "SEDD", "D3PM", "CTMC", "LLMs", "LLM", "dLLMs", "dLLM",
    "Fast-dLLM", "Sparse-dLLM", "Dynamic-dLLM", "GCG", "AG-GRPO", "SLIM-RL",
    "GRPO", "MMaDA", "LaViDa", "DIFFA", "PerceptionDLM", "TrajDLM", "LEAF",
    "Diff4TST", "DOS", "MoE", "KV", "GUI", "SUBS", "MedV",
]


def protect_acronyms(title: str) -> str:
    for a in ACRONYMS:
        title = re.sub(r"(?<![{\\A-Za-z])" + re.escape(a) + r"(?![}A-Za-z])", "{" + a + "}", title)
    return title


def parse_bib(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    entries = {}
    for block in re.split(r"\n(?=@)", text):
        m = re.match(r"@\w+\{([^,]+),", block)
        if m:
            entries[m.group(1)] = block
    return entries


def field(block: str, name: str):
    m = re.search(r"(?m)^\s*" + name + r"\s*=\s*\{(.*)\},?\s*$", block)
    return m.group(1).strip() if m else ""


def main():
    refs = json.loads((ROOT / "src" / "refs.json").read_text(encoding="utf-8"))
    source = parse_bib(SRC_BIB)
    out = []
    missing = []
    for alias, old_key in refs.items():
        block = source.get(old_key)
        if not block:
            missing.append(alias)
            continue
        title = protect_acronyms(TITLE_FIX.get(alias) or field(block, "title"))
        authors = AUTHORS.get(alias) or field(block, "author")
        entry_type, venue, year, pages = VENUE[alias]
        doi = field(block, "doi")
        if entry_type == "article" and venue.startswith("arXiv preprint"):
            doi = ""
        lines = [f"@{entry_type}{{{alias},"]
        lines.append(f"  author = {{{authors}}},")
        lines.append(f"  title = {{{title}}},")
        if entry_type == "inproceedings":
            lines.append(f"  booktitle = {{{venue}}},")
        else:
            lines.append(f"  journal = {{{venue}}},")
        lines.append(f"  year = {{{year}}},")
        if pages:
            lines.append(f"  pages = {{{pages}}},")
        if doi:
            lines.append(f"  doi = {{{doi}}},")
        lines.append("}")
        out.append("\n".join(lines))
    OUT.write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {len(out)} entries; missing {missing}")


if __name__ == "__main__":
    main()

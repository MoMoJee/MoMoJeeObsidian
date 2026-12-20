"""从精读选文生成 references.bib 与 refs.json（97 条）。

数据源：data/bib_match.csv（slug -> 原 bib 键）。
旧版 69 条沿用 build_references.py 中已核对的会议信息；新增条目按原 bib
字段回退，匿名条目用 PDF 首页作者补齐。
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from build_references import AUTHORS, TITLE_FIX, VENUE, parse_bib, field

ROOT = Path(__file__).resolve().parents[1]
SRC_BIB = Path(r"D:\PROJECTS\LiteratureSearcher\候选算法\03_LLaDA\LLaDA-dLLM-综述参考文献.bib")

NEW_ALIAS = {
    "Han2026C2DLMCausalConceptGu": "han2026c2dlm",
    "Shankar2026PseudoLikelihoodTrai": "shankar2026padre",
    "Gong2023DiffuSeqv2BridgingDi": "gong2024diffuseqv2",
    "Zhou2024DiffusionNATSelfProm": "zhou2023diffusionnat",
    "Han2023SSDLMSemiautoregress": "han2023ssdlm",
    "Gulrajani2023LikelihoodBasedDiffu": "gulrajani2023plaid",
    "Xu2024EnergyBasedDiffusion": "xu2024edlm",
    "arXiv2024ScalingDiffusionLanguage": "gong2025adapt",
    "Gupta2026HierarchicalMaskedDi": "gupta2026hdm",
    "Rout2025AnchoredDiffusionLan": "rout2025anchor",
    "Li2025BreakingARsSamplingB": "li2025bound",
    "Chen2023ACheaperandBetterDif": "chen2023softmask",
    "Nie2026ImprovedLargeLanguag": "nie2026illada",
    "anon2026dLLMAcceleratingDiff": "du2026r2",
    "Zou2026BreakingBlockBoundar": "zou2026ahd",
    "Li2026TowardsEfficientandE": "li2026adadlm",
    "Bai2026PrismEfficientTestTi": "bai2026prism",
    "2026DiffusionLanguageMod": "huang2025mcts",
    "Long2026FocusdLLMAcceleratin": "long2026focus",
    "Zhang2026EfficientLongContext": "zhang2026blocksparse",
    "Wang2026EfficientOnDeviceDif": "wang2026npu",
    "2026GD1dLLMSimpleDiffusi": "zhou2026dllm",
    "Chen2026TRIMSTrajectoryRanke": "chen2026trims",
    "Xia2026TProgressiveBlockSca": "xia2026tstar",
    "2026AdvancingReasoningin": "xie2025dpr",
    "Yu2026ReviseDontFreezeSamp": "yu2026scope",
    "Asada2026PrincipledSelfCorrec": "asada2026ucb",
    "Gwak2025RewardWeightedSampli": "gwak2025rws",
    "Yao2026TimeROMEDLMTemporalC": "yao2026timerome",
    "Gushchin2026AlphaDiffusionLangua": "gushchin2026alpha",
    "anon2026AComparativeanalysis": "goel2026layer",
    "anon2026PromptCompressioninD": "huang2026compress",
    "anon2026ADiagnosticStudyofFa": "merimi2026faith",
    "Jun2026JUMPEfficientMembers": "jun2026jump",
    "Qi2025STEADRobustProvablyS": "qi2025stead",
    "Sun2026TrainingDiffusionLan": "sun2026dibo",
    "Tae2025TESS2ALargeScaleGene": "tae2025tess2",
    "arXiv2025MercuryUltraFastLanguage": "khanna2025mercury",
    "arXiv2025SeedDiffusionALargeScale": "song2025seed",
    "arXiv2025Dream7BDiffusionLargeLan": "ye2025dream",
    "Yu2026DSLLLaDAScalingConti": "yu2026dsl",
}

NEW_AUTHORS = {
    "goel2026layer": "Raghavv Goel and Risheek Garrepalli and Sudhanshu Agrawal and Chris Lott and Mingu Lee and Fatih Porikli",
    "huang2026compress": "Sterling Huang and Jiakang Xu and Abigayle Brown",
    "merimi2026faith": "Zaynab Merimi and Noussayba El Marrakchi and Arthur Satouf",
    "du2026r2": "Zhenbang Du and Kejing Xia and Xinrui Zhong and Yonggan Fu and Nicolai Oswald and Binfei Ji and Brucek Khailany and Pavlo Molchanov and Yingyan Lin",
}

# 原 bib 中会议字段缺失或错误的条目，按 PDF 首页与正式发表信息补齐
NEW_VENUE = {
    "han2026c2dlm": ("article", "arXiv preprint", "2026", ""),
    "shankar2026padre": ("article", "arXiv preprint", "2026", ""),
    "gong2024diffuseqv2": ("article", "arXiv preprint arXiv:2310.05793", "2024", ""),
    "zhou2023diffusionnat": ("inproceedings", "Findings of the Association for Computational Linguistics: EMNLP 2023", "2023", "6045--6061"),
    "han2023ssdlm": ("inproceedings", "Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics", "2023", "675--692"),
    "gulrajani2023plaid": ("article", "arXiv preprint arXiv:2305.13301", "2023", ""),
    "xu2024edlm": ("inproceedings", "International Conference on Learning Representations", "2024", ""),
    "gong2025adapt": ("article", "arXiv preprint arXiv:2410.18514", "2025", ""),
    "gupta2026hdm": ("article", "arXiv preprint", "2026", ""),
    "rout2025anchor": ("article", "arXiv preprint arXiv:2505.20288", "2025", ""),
    "li2025bound": ("article", "arXiv preprint", "2025", ""),
    "chen2023softmask": ("inproceedings", "Findings of the Association for Computational Linguistics: ACL 2023", "2023", "5741--5755"),
    "nie2026illada": ("article", "arXiv preprint", "2026", ""),
    "du2026r2": ("article", "arXiv preprint arXiv:2604.18995", "2026", ""),
    "zou2026ahd": ("article", "arXiv preprint", "2026", ""),
    "li2026adadlm": ("article", "arXiv preprint", "2026", ""),
    "bai2026prism": ("article", "arXiv preprint", "2026", ""),
    "huang2025mcts": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics: System Demonstrations", "2026", ""),
    "long2026focus": ("article", "arXiv preprint", "2026", ""),
    "zhang2026blocksparse": ("article", "arXiv preprint", "2026", ""),
    "wang2026npu": ("article", "arXiv preprint", "2026", ""),
    "zhou2026dllm": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics: System Demonstrations", "2026", "78--88"),
    "chen2026trims": ("article", "arXiv preprint", "2026", ""),
    "xia2026tstar": ("article", "arXiv preprint", "2026", ""),
    "xie2025dpr": ("inproceedings", "Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics", "2026", ""),
    "yu2026scope": ("article", "arXiv preprint", "2026", ""),
    "asada2026ucb": ("article", "arXiv preprint", "2026", ""),
    "gwak2025rws": ("article", "arXiv preprint", "2025", ""),
    "yao2026timerome": ("article", "arXiv preprint", "2026", ""),
    "gushchin2026alpha": ("article", "arXiv preprint", "2026", ""),
    "goel2026layer": ("article", "arXiv preprint arXiv:2603.07475", "2026", ""),
    "huang2026compress": ("article", "arXiv preprint arXiv:2605.17932", "2026", ""),
    "merimi2026faith": ("article", "arXiv preprint arXiv:2610.29602", "2026", ""),
    "jun2026jump": ("article", "arXiv preprint", "2026", ""),
    "qi2025stead": ("article", "arXiv preprint", "2025", ""),
    "sun2026dibo": ("article", "arXiv preprint", "2026", ""),
    "tae2025tess2": ("article", "arXiv preprint arXiv:2502.09992", "2025", ""),
    "khanna2025mercury": ("article", "arXiv preprint arXiv:2506.17298", "2025", ""),
    "song2025seed": ("article", "arXiv preprint arXiv:2507.15597", "2025", ""),
}

TITLE_OVERRIDE = {
    "nie2025": "Large Language Diffusion Models",
    "li2025bound": "Breaking AR's Sampling Bottleneck: Provable Acceleration via Diffusion Language Models",
    "xia2026tstar": "T*: Progressive Block Scaling for Masked Diffusion Language Models Through Trajectory Aware Reinforcement Learning",
}

SKIP_TITLE_PREFIX = re.compile(r"^(?:#\s*|-\s*|\ufeff)+")


def clean_title(title: str) -> str:
    title = SKIP_TITLE_PREFIX.sub("", title).strip()
    return title.replace("  ", " ")


def clean_authors(authors: str) -> str:
    authors = authors.replace("Association for Computational Linguistics 2026 and ", "")
    return authors.strip()


def build():
    refs = json.loads((ROOT / "src" / "refs.json").read_text(encoding="utf-8"))
    correction_path = ROOT / "data" / "bib_corrections.json"
    corrections = json.loads(correction_path.read_text(encoding="utf-8")) if correction_path.exists() else {}
    alias_by_key = {v: k for k, v in refs.items()}
    rows = list(csv.DictReader(open(ROOT / "data" / "bib_match.csv", encoding="utf-8-sig")))
    source = parse_bib(SRC_BIB)
    out, mapping = [], {}
    for row in rows:
        key = row["bibkey"]
        alias = alias_by_key.get(key) or NEW_ALIAS[key]
        mapping[alias] = key
        block = source[key]
        title = clean_title(TITLE_OVERRIDE.get(alias) or TITLE_FIX.get(alias) or field(block, "title")).replace("\u2019", "'")
        authors = NEW_AUTHORS.get(alias) or AUTHORS.get(alias) or clean_authors(field(block, "author"))
        if alias in VENUE:
            entry_type, venue, year, pages = VENUE[alias]
        elif alias in NEW_VENUE:
            entry_type, venue, year, pages = NEW_VENUE[alias]
        else:
            raise KeyError(f"no venue for {alias}")
        doi = field(block, "doi")
        if entry_type == "article" and venue.startswith("arXiv preprint"):
            doi = ""
        correction = corrections.get(alias, {})
        authors = correction.get("author", authors)
        venue = correction.get("booktitle", correction.get("journal", venue))
        year = correction.get("year", year)
        pages = correction.get("pages", pages)
        doi = correction.get("doi", doi)
        lines = [f"@{entry_type}{{{alias},", f"  author = {{{authors}}},", f"  title = {{{{{title}}}}},"]
        lines.append(f"  {'booktitle' if entry_type == 'inproceedings' else 'journal'} = {{{venue}}},")
        lines.append(f"  year = {{{year}}},")
        if pages:
            lines.append(f"  pages = {{{pages}}},")
        if doi:
            lines.append(f"  doi = {{{doi}}},")
        lines.append("}")
        out.append("\n".join(lines))
    (ROOT / "manuscript" / "references.bib").write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "src" / "refs.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("entries", len(out), "aliases", len(mapping))


if __name__ == "__main__":
    build()

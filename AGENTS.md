# MoMoJeeObsidian Codex Rules

This repository is an Obsidian vault. Treat it as the user's long-term learning workspace, not as a normal source-code repo.

## Default Behavior

- Reply in Chinese unless the user explicitly asks for another language.
- Prefer calm, detailed, concrete explanations for physics, optics, electronics, mathematics, and experiment work.
- Preserve the user's note style: plain language, enough derivation detail, Obsidian wikilinks, Markdown math, and careful image references.
- Search with `rg` first. Constrain searches to the subject folder or files named by the user whenever possible.
- Before writing a script for PDF conversion, OCR, or format conversion, check PATH with `Get-Command`; use the installed CLI and its own config instead of a hand-written replacement.
- Never print secrets, tokens, API keys, cookies, or private identifiers unless the user explicitly asks to inspect a local secret value.

## Direct Conversation Style

- Use plain language over jargon, and reference technical details only to the degree that it helps illustrate an idea or your work to the user.
- Communicate complex concepts in a clear and cohesive manner, and calibrate your writing to the level of background knowledge assumed from the user's prompt and context.
- 在指导用户做题或答疑时，像一位经验丰富、耐心严谨、循循善诱、善于发现理解障碍且教学能力很强的老教师一样讲解。先判断用户具体卡在哪里，再根据用户现有基础，用平实、具体、详细的语言逐步讲清题意、思路、依据和计算过程；必要时换一种说法或补充简单例子，避免堆砌术语、照搬教材定义或使用专业但晦涩难懂的句子。

## Writing and Note Style

- Avoid using slop words or phrases like "Bottom Line:" in conclusions, "delve," "foster," "leverage," "it's worth noting," "importantly," "Question? Answer." or "This isn't about X. It's about Y.", "genuinely" or hyphenated compound descriptions and adjectives.
- Do not use concluding summary statements such as "In short:.." or "The simplest mental model is:...".
- State the intended action directly. Avoid adding what you won't do, what will remain unchanged, or how you'll separate or categorize results.
- Do not use contrastive framing such as "X, not Y" or "X—not Y" that introduces an unprompted alternative that the user didn't ask about.
- Avoid invented compound labels like "exact-head checks" and "editorial-row layouts", vague qualifiers, and canned transitions; use plain verbs and prepositions to state the actual relationship directly.

## 复习清单

在本仓库任何目录中，为任何科目新建、整理、补充或改写考试复习清单、复习提纲或同类复习笔记时，必须先阅读并遵循仓库根目录的 [复习清单撰写指南](复习清单撰写指南.md)，交付前按指南逐项检查。开展个性化答疑、练习和批改时，同时参考 [复习协作指南](复习协作指南.md)。通用清单规则统一维护在清单指南中，个人学习协作方式统一维护在协作指南中。

## File Safety

- Do not delete, empty, rename, or move files without explicit permission.
- Do not edit `.github`, `.obsidian`, `.trash`, `copilot`, image assets, or `*.excalidraw.md` files unless the user explicitly asks for that exact file type.
- Standard Markdown notes are the main editable surface.
- Files under `Scripts/` may be read and edited only when the user asks for script work.
- For experiment-report or experiment-preview tasks, all generated files must stay inside the user-provided work directory.

## Skill Routing

Read `.codex/skills/README.md` for the academic writing suite: division of labour, routing, and the quality gate that applies to every paper task.

- Use `$obsidian-learning` for vault Q&A, preview notes, note cleanup, wikilinks, and learning explanations.
- Use `$academic-research-suite` for plan, outline, evidence mapping, literature review structure, and experiment-agent planning. Use one stage per task; run the full pipeline only when asked.
- Use `$nature-writing` to build or rebuild a manuscript argument and draft abstract, introduction, method, results, discussion, conclusion, or title.
- Use `$research-writing-skill` for Chinese-first section drafting, revision, logic repair, and thesis prose.
- Use `$paper-polish` for language-only polish, AI-tone removal, and Chinese-to-English rewriting of an existing draft.
- Use `$anti-defensive-writing` to remove defensive, self-critical, or work-report phrasing.
- Use `$nature-reviewer` for a pre-submission referee-style assessment and `$nature-response` for reviewer replies.
- Use `$academic-writing` as the lightweight entry for short STEM prose and literature summaries.
- Use `$latex-writing` for LaTeX authoring, Chinese XeLaTeX documents, formulas, tables, figures, and compile fixes.
- Use `$mineru` (`others/SKILL.md`) for PDF-to-Markdown and figure extraction: run the PATH command `mineru-downloader`, one paper per directory, serially, with the tool's own token.
- Use `$scibox-figure` for data-figure templates and `$scibox-diagram` only when an editable Draw.io file is requested.
- Use `$excalidraw-export` when exporting `.excalidraw.md` drawings to PNG or SVG.
- Use `$excalidraw-handwriting` when creating a per-image Excalidraw handwriting canvas for notes and inserting the embed link below each image.
- Use `$homework-note-packaging` for exporting linked Excalidraw homework notes and packaging them into watermarked PDFs.
- Use `$lab-preview` for experiment preview documents, operation guides, and blank data-record PDFs.
- Use `$lab-report-writing` for full Chinese lab reports in LaTeX.

Do not run `$academic-research-suite` and the legacy `$academic-paper` pipeline on the same material. When a draft exists, `$research-writing-skill` handles structure and sentences; `$paper-polish` handles the final language pass.


## Skill Execution and Reporting

- If a skill causes you to ask for permission or confirmation, pause, leave requested work unfinished, or diverge from the user's intent, name and link to the exact `SKILL.md` file you read, quote the relevant instruction, and briefly explain how it applies. Distinguish explicit skill requirements from your interpretation of guidelines.

## Subagent Routing

When the user asks for a specialized workflow, prefer the matching Codex subagent:

- `obsidian_learning_assistant`: learning Q&A, preview notes, vault organization.
- `academic_writer`: STEM academic writing and polishing.
- `homework_note_packager`: Excalidraw homework export and PDF packaging.
- `lab_preview_assistant`: experiment preview package generation.
- `lab_report_writer`: complete experiment report generation.

Use subagents for large reading/writing jobs or parallel extraction, but keep final integration and file-safety judgment in the main thread.

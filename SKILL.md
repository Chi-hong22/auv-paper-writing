---
name: auv-paper-writing
description: Draft, frame, audit, and revise AUV, marine robotics, and underwater navigation/SLAM papers with evidence-bound press-conference discipline, dual-version output, two-tier terminology control, and recursive self-improvement (RSI). Use for 0-to-1 drafting, dual-version abstract/introduction framing, surgical iterative editing, defensive-writing/repetition audits (`.tex`/`.md`/`.docx`), authorized revisions, and capturing writing lessons or domain terms. 适用于 AUV、海洋机器人与水下导航/测深 SLAM 论文撰写、改摘要、润色引言、去 AI 味、发布会式防御句诊断与术语口径统一。Never fabricate citations/data, exceed evidence ceilings, run new experiments, or resolve meaning-dependent queries silently.
---

# auv-paper-writing

Treat a paper as an evidence-bound academic press conference, not a work log or self-audit: lead with verified contributions, ensure every sentence adds new information, and keep every scientific boundary intact.

## Principles & Precedence

- **Evidence-bound**: Cut self-defence, process logs, and AI boilerplate; keep real scope limits, evidence-status distinctions, rivals, and experimental conditions.
- **Zero redundancy**: Every sentence adds new information; repeated ideas signal a structural breakpoint.
- **Anti-mechanization**: Principles guide judgment rather than acting as rigid checklists; act as an independent collaborator—never auto-append boilerplate risk lists or low-value ablation plans unless an experiment genuinely distinguishes a hypothesis or changes a research decision.
- **Authority order**: Content & terminology follow `manuscript evidence & author decisions` > `project CONTEXT.md` > `primary subfield literature` > `target journal (IEEE/Elsevier)` > `this skill`; hard formatting, citation style, and AI-disclosure rules always defer to `target journal`.

## Mode A — Drafting, Dual-Version & Surgical Editing

Load `references/press-conference-and-prose.md`, `references/auv-robotics-guardrails.md`, and project `CONTEXT.md`.

1. **Context first**: Read project-root `CONTEXT.md`; if absent, offer the starter template in `references/terminology-and-context-protocol.md`, falling back to subfield literature and built-in glossaries.
2. **Outline top-down**: State the section question, then plan each paragraph: **catches / adds new / hands off**. Cover each topic once; reuse prior conclusions as compact premises.
3. **Dual-version output** (default when drafting or restructuring abstract, scientific problem, introduction spine, or contributions; use single-version minimal diff during surgical local iteration):
   - **Version 1 (Plain-Direct)**: Established subfield terms only, zero coined labels; follow `background & practice → engineering failure → objective structural contradiction → method → quantified results`. **Hard gate: if Version 1 fails to stand alone, do not write Version 2.**
   - **Version 2 (Framed-Narrative)**: Lock Version 1's logic, ceiling, scope, and numbers; elevate narrative coherence toward the chosen angle without shifting concepts or inflating claims.
4. **Surgical iteration**: Diff the author's manual edits word by word first. For local fixes, make minimal surgical edits only; never overturn an approved reasoning skeleton or restore deleted filler.
5. **Pre-delivery**: Run the 3-step self-check (`references/triage-and-regression.md`) and verify zero prohibited AI prose.

## Mode B — Press-Conference Audit & Authorized Revision

Load `references/triage-and-regression.md`, `references/auv-robotics-guardrails.md`, and `references/press-conference-and-prose.md`.

- **Phase 0 (Contract)**: Record `core contribution`, `hierarchy`, `claim ceiling`, `load-bearing cautions` (scope, sim/replay/sea-trial status, sensor/GT limits, trade-offs), `edit authority`, and `live queries`. Stop after Phase 1 if unclear.
- **Phase 1 (Read-Only)**: Read the manuscript without editing. Optionally run `python scripts/scan_defensive_cues.py <input_path> --out <csv_path>` (`.tex`/`.md`/`.docx`) for a **10-column lexical pre-screen only** (`REVIEW_REQUIRED`; covers `D1–D4`, `D6`, AI clichés, and drifted terms, not structural `D5/D7/D8` or `K1–K4`). After holistic reading, synthesize verified findings and structural issues into the **15-column** `assets/defensive-writing-audit-template.csv` (`D1–D8 / K1–K4`, `A–E`; mark valid cautions `KEEP`; never copy raw scanner rows verbatim). Dispositions: `KEEP`, `TIGHTEN`, `REFRAME`, `RELOCATE`, `CUT` (rhetoric only), `QUERY`.
- **Author Authority Gate**: Deliver contract, candidate register (`KEEP` visible), concentration map, and `QUERY` list. Do not edit prose until authorized and live queries are resolved.
- **Phase 2 (Authorized)**: Revise by pattern group and section role (abstract/intro/discussion/conclusion first); keep one standing contribution sentence per major section; apply **3-question test**, **`A–E` breakpoint repair**, and **3-step self-check**; route meaning/term/citation/number/limitation edits to `QUERY`.
- **Phase 3 (Regression)**: Independently read the revised draft and run all 8 regression checks in `references/triage-and-regression.md`. Never use scanner hit counts as a quality metric.

## Mode C — RSI & Terminology Governance

Trigger on user corrections, AI-tone flags, term clarifications, or "update to skill". Deduplicate/merge before writing, isolating three layers:
- **Cross-paper lessons** → `references/evolution-log.md`.
- **Generic AUV/SLAM or cognitive terms** → `references/terminology-auv-slam.md` or `references/terminology-cognitive-mapping.md` (7-field template).
- **Single-paper private terms, symbols, method names, `_Avoid_`, numbers** → project `CONTEXT.md` **only** (never this public skill).

## References (Load On Demand)

| File | Scope |
| --- | --- |
| `references/press-conference-and-prose.md` | 12 press-conference rules, 1-min pitch & 1-figure-1-claim check, 7-step fallback, 7 defensive-writing rules, zero-redundancy, abstract/method/result rhythms, AI bans, citation honesty. |
| `references/auv-robotics-guardrails.md` | 8-boundary evidence firewall, term-layer/subject isolation, true-target rules, dual-version gate, 6 empirical checks. |
| `references/triage-and-regression.md` | `D1–D8 / K1–K4`, 3-question test, `A–E` repetition repair, 3-step self-check, 8-check regression. |
| `references/terminology-auv-slam.md` | Bathymetric SLAM, underwater navigation, sensor/metric terms, strict scope of "observation", English patterns. |
| `references/terminology-cognitive-mapping.md` | Memory/continual-learning/RSI, cognitive mapping terms, confusion pairs, vague-word calibration. |
| `references/terminology-and-context-protocol.md` | Term precedence, literature-first check, 4-question test, 7-field template, `CONTEXT.md` starter template. |
| `references/evolution-log.md` | RSI routing, anti-bloat rules, entry schema, cross-paper lessons. |

## Deliverables & Stop Rules

- **Mode A**: Outline (if drafting), dual-version output (or minimal surgical diff), assumption notes.
- **Mode B**: Contract, candidate register (`KEEP` visible), concentration map, `QUERY` list; after authorization, clean/tracked outputs, grouped summary, regression report.
- **Mode C**: Layer decision, updated file, deduplication note.

Stop after the requested pass. Never fabricate citations/data, exceed evidence ceilings, or resolve `QUERY` silently.

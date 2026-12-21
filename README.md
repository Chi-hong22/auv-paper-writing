# auv-paper-writing

[中文说明](README.zh-CN.md)

**Academic paper drafting, evidence-bound press-conference revision, and recursive self-improvement (RSI) skill for AUV, marine robotics, underwater navigation, and SLAM research.**

> **Core principles:** (1) Remove rhetorical defensiveness, not scholarly caution (**contribution → evidence → qualification**). (2) Every sentence adds new information; repetition refers to information, not vocabulary. (3) Keep general craft in this public skill and paper-specific terms isolated in project-root `CONTEXT.md`.

---

## Core Guardrails

* **Evidence firewall**: Never conflate simulation, offline replay, tank/lake tests, and sea trials; proof-of-concept vs. onboard real-time deployment; localization accuracy vs. map consistency; place-recognition candidates vs. verified loop-closure constraints; proxy/auxiliary metrics vs. final task gain over strong simple baselines.
* **Terminology & math integrity**: Separate mission terms (`cross-track` / `along-track`) from scientific terms (`over time` / `across sequential survey passes`); restrict `observation` to current sensor input; never silently alter equations, symbols, units, coordinate frames, values, or citations.

---

## Three Operating Modes

### Mode A — Drafting & Dual-Version Output

* **Context & outline first**: Read project-root `CONTEXT.md` (if present) and outline each paragraph's progression (pick up / new info / hand off) before writing prose.
* **Dual-version output** (default when drafting or restructuring abstracts, research gaps, introduction arcs, and contributions; single-version minimal diff for local surgical edits):
  1. **Version 1 (Plain-Direct Academic)**: Established domain terms only, zero buzzwords, four-beat logic (`background & prior practice → engineering failure → objective structural contradiction → method → quantitative results`). **If Version 1 does not hold, framing is forbidden.**
  2. **Version 2 (Framed-Narrative Academic)**: Elevates cohesion on top of Version 1 without crossing the claim ceiling.
* **Inherited surgical editing**: Diff the author's manual edits first; apply minimal surgical replacements without overturning an approved skeleton or restoring deleted filler.

### Mode B — Evidence-Bound Press-Conference Diagnostic & Revision

**Diagnosis does not authorize rewriting.**

```mermaid
flowchart LR
    P0["Phase 0: Contract"] --> P1["Phase 1: Diagnostic (D1-D8 / K1-K4)"]
    P1 --> Gate{"Author authority?"}
    Gate -- No --> Out1["Audit Register + Queries"]
    Gate -- Yes --> P2["Phase 2: Revision (3Q + A-E)"]
    P2 --> P3["Phase 3: Engineering Regression"]
```

* **Phase 0 (Contract)**: Lock core contribution, claim ceiling, load-bearing cautions, edit authority, and author queries; stop at diagnosis if unclear.
* **Phase 1 (Read-Only Diagnostic)**: Audit holistically (optional `scripts/scan_defensive_cues.py` pre-screen) by contextual function:
  * **Defensive (`D1–D8`)**: `D1` self-deprecation, `D2` anticipatory defence, `D3` stacked hedge, `D4` work-log narration, `D5` buried contribution, `D6` volunteered loss, `D7` overbroad negative self-judgment, `D8` misplaced caveat.
  * **Load-bearing (`K1–K4`)**: `K1` scope condition, `K2` evidence status, `K3` failure case / rival explanation, `K4` reproducibility or method limit. High `KEEP` counts reflect rigor, not failed revision.
* **Phase 2 (Concentrated Revision)**: Pass the **Three-Question Test** (*function? what boundary disappears? ceiling preserved?*) before assigning `KEEP / TIGHTEN / REFRAME / RELOCATE / CUT / QUERY`. Repair redundancy via **A–E Repetition Breakpoints**: `A` structural echo (keep), `B` detour restatement (move/cut detour), `C` split topic (merge), `D` long back-reference (`this/these + head noun`), `E` synonym drift (restore canonical term).
* **Phase 3 (Engineering Regression)**: Check claim delta, sim/replay/sea-trial status, equations/symbols/units/frames, figure/table cross-references, citations, and non-promotional voice.

### Mode C — RSI & Two-Tier Terminology

Triggered when the user corrects phrasing, flags AI-style prose, adds terms, or updates the skill:

| Layer | Destination | Rule |
| :--- | :--- | :--- |
| Cross-paper lessons | `references/evolution-log.md` | Deduplicate & merge (anti-bloat) |
| AUV / SLAM / cognitive terms | `references/terminology-auv-slam.md` or `references/terminology-cognitive-mapping.md` | Verify literature; use 7-field template |
| Single-paper terms & `_Avoid_` | Project-root `CONTEXT.md` | Never write into public skill |

* **Authority**: `Project CONTEXT.md` > `Primary subfield literature` > `Skill glossaries`.
* **7-field template**: `English term → recommended Chinese → defined object → math / data-structure counterpart → validity conditions → paper example → nearby concepts not to confuse`.

---

## Automated Cue Scanner & Audit Register

Zero-dependency Python standard-library scanner (`scripts/scan_defensive_cues.py`) supporting **`.tex`**, **`.md`**, and **`.docx`**:

```bash
python scripts/scan_defensive_cues.py manuscript.tex --out defensive-writing-candidates.csv
```

Also accepts `.md` and `.docx`. Follows LaTeX `\input`/`\include` child files (with cycle protection), strips citation/label/URL arguments, skips LaTeX comments (`%`, keeping `\%`) and math/code environments, Markdown frontmatter/tables/code/math blocks, and Word tracked deletions (while tracking heading text for `section`), and flags bilingual `D1–D4`, `D6`, prohibited AI rhetoric (including LaTeX `---`), and vague/drifted terms.

> **10-column lexical pre-screen vs. 15-column audit register**: The scanner outputs a 10-column candidate pre-screen (`REVIEW_REQUIRED`; raw counts are never a quality score). Structural issues (`D5`, `D7`, `D8`) and load-bearing cautions (`K1–K4`) require holistic reading and are synthesized into `assets/defensive-writing-audit-template.csv`. Regression tests live in `scripts/test_scan_defensive_cues.py`.

---

## Repository Structure

```text
auv-paper-writing/
├── README.md
├── README.zh-CN.md
├── SKILL.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── assets/
│   └── defensive-writing-audit-template.csv
├── references/
│   ├── press-conference-and-prose.md
│   ├── auv-robotics-guardrails.md
│   ├── triage-and-regression.md
│   ├── terminology-auv-slam.md
│   ├── terminology-cognitive-mapping.md
│   ├── terminology-and-context-protocol.md
│   └── evolution-log.md
└── scripts/
    ├── scan_defensive_cues.py
    └── test_scan_defensive_cues.py
```

* `SKILL.md` & `agents/`: Mode A/B/C router, stop rules, and skill metadata.
* `references/` (prose, guardrails, triage): Press-conference & zero-redundancy rules, AUV firewall, `D1–D8 / K1–K4`, `A–E` breakpoints, and engineering regression.
* `references/` (terminology & RSI): Curated AUV/cognitive glossaries, 7-field & `CONTEXT.md` protocol, and RSI evolution log.
* `scripts/` & `assets/`: Bilingual `.tex`/`.md`/`.docx` cue scanner and audit CSV template.

---

## Installation

```bash
# macOS / Linux
git clone https://github.com/Chi-hong22/auv-paper-writing.git ~/.codex/skills/auv-paper-writing
```

```powershell
# Windows (PowerShell)
git clone https://github.com/Chi-hong22/auv-paper-writing.git "$env:USERPROFILE\.codex\skills\auv-paper-writing"
```

Restart your agent and invoke as `auv-paper-writing` or `$auv-paper-writing`.

---

## Example Prompts

**1. Drafting & Dual-Version Output (Mode A)**
```text
Use $auv-paper-writing to draft the Abstract and Section I gap for my AUV bathymetric SLAM paper. Read project CONTEXT.md first, outline each paragraph's new info, and output Version 1 (Plain-Direct) before Version 2 (Framed-Narrative) within the evidence ceiling.
```

**2. Read-Only Diagnostic & Revision (Mode B)**
```text
Use $auv-paper-writing to run a read-only diagnostic on manuscript.tex. Pre-screen with scripts/scan_defensive_cues.py, build the Phase 0 contract, classify D1–D8 / K1–K4 (keep KEEP visible), and flag A–E breakpoints. Proceed to Phase 2–3 only after approval.
```

**3. RSI Feedback & Terminology Update (Mode C)**
```text
Use $auv-paper-writing (Mode C): merge today's general lesson into references/evolution-log.md, add the verified term to references/terminology-auv-slam.md via the 7-field template, and keep paper-specific acronyms and _Avoid_ rules in project CONTEXT.md.
```

---

## Scope & Responsible Use

* **Built for**: Drafting, surgical polishing, and auditable revision of bilingual AUV/marine robotics/SLAM papers (`.tex`, `.md`, `.docx`). The general evidence framework applies across underwater robotics, while built-in glossaries and examples currently focus on bathymetric SLAM, degeneracy-aware/robust back-ends, imaging-sonar SLAM, and spatial cognitive mapping (other subfields grow organically via Mode C).
* **Not built for**: Literature search, citation/data fabrication, blind hedge deletion, unauthorized rewriting, or putting unpublished private details into a public repo. Authors remain accountable for verifying all claims, math, data, citations, and AI disclosure compliance.

---

## Acknowledgment & License

Adapted from the MIT-licensed [`lensback940701/Evidence-Bound-Press-Conference-Revision-Skill`](https://github.com/lensback940701/Evidence-Bound-Press-Conference-Revision-Skill) (Copyright © 2026 `lensback940701`), which originated the press-conference revision workflow, `D1–D8 / K1–K4` taxonomy, three-question test, and `REVIEW_REQUIRED` scanner pattern.

Licensed under the [MIT License](LICENSE).

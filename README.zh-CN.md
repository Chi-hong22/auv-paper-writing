# auv-paper-writing

[English](README.md)

**面向 AUV、海洋机器人、水下导航与 SLAM 领域的学术论文撰写、证据约束型“发布会式”修订与自进化（RSI）Skill。**

> **核心原则：**（1）减少修辞性防御，不减少学术审慎（**贡献 → 证据 → 限定**）。（2）每句须新增信息；重复指信息而非词语。（3）通用方法留在公开 Skill，单篇私有术语隔离于项目根目录 `CONTEXT.md`。

---

## 核心护栏

* **证据防火墙**：严禁混同仿真、离线回放、水池/湖试与海试；严禁混同原理验证与机载实时部署、定位精度与建图一致性、地点识别候选与已验证回环约束，以及过程/代理指标与相对强简单基线的最终任务收益。
* **术语与公式完整**：区分工程航迹层（跨测线/同测线）与科学问题层（跨时序）；限定“观测（observation）”仅指当前传感器输入；不悄然改动公式、符号、单位、坐标系、数值与引文。

---

## 三大工作模式

### 模式 A — 撰写与双版本输出

* **先读上下文、再搭骨架**：优先读取项目 `CONTEXT.md`，动笔前写清每段三件事（接住上段 / 新增信息 / 留给下段）。
* **双版本输出**（首次起草或重构摘要、科学问题、引言主线与贡献时默认启用；局部外科微调仅输出单版本最小改动）：
  1. **版本一（直白简洁学术版）**：仅用学科通行术语，零造词零包装，立住四拍逻辑（`背景与现有做法 → 工程失效 → 客观结构性矛盾 → 本文方法 → 量化结果`）。**版本一立不住，禁止包装。**
  2. **版本二（学术故事包装版）**：在版本一骨架与证据上限内升维叙事，绝不扩大主张。
* **继承性外科修改**：多轮迭代先逐字比对用户手改增删，局部润色只做最小替换，不掀翻骨架，不写回已删废词。

### 模式 B — 证据约束型“发布会式”诊断与修订

**诊断不自动授权改写。**

```mermaid
flowchart LR
    P0["Phase 0: 契约"] --> P1["Phase 1: 只读诊断 (D1-D8 / K1-K4)"]
    P1 --> Gate{"作者授权？"}
    Gate -- 否 --> Out1["诊断登记表 + 待决项"]
    Gate -- 是 --> P2["Phase 2: 修订 (三问 + A-E 断点)"]
    P2 --> P3["Phase 3: 工科全稿回归"]
```

* **Phase 0（契约）**：锁定核心贡献、主张上限、承重型限定、修改权限与待决项；权限或上限不清则止于诊断。
* **Phase 1（只读诊断）**：通读全稿（可选 `scripts/scan_defensive_cues.py` 预筛）按上下文功能归类：
  * **防御表达（`D1–D8`）**：`D1` 自我贬低、`D2` 预防性辩护、`D3` 叠加限定、`D4` 工作日志叙述、`D5` 被掩埋贡献、`D6` 主动示弱、`D7` 过度负面自评、`D8` 放错位置的限定。
  * **承重限定（`K1–K4`）**：`K1` 适用范围、`K2` 证据状态、`K3` 失效/负结果/竞争解释、`K4` 可复现性或方法局限。大量 `KEEP` 代表严谨，并非修订失败。
* **Phase 2（集中修订）**：每处修改先过**三问测试**（*功能？删后丢何边界？守住上限？*），再落入 `KEEP / TIGHTEN / REFRAME / RELOCATE / CUT / QUERY`。按 **A–E 重复断点**修冗余：`A` 结构呼应（保留）、`B` 绕路重讲（挪/删绕路）、`C` 同题拆分（合并）、`D` 过长回指（“这一/这种 + 中心词”）、`E` 近义词漂移（改回原术语）。
* **Phase 3（工科回归）**：核查主张变化、仿真/回放/海试口径、公式/符号/单位/坐标系、图表交叉引用、引文及非宣传语态。

### 模式 C — RSI 自进化与双层术语体系

用户纠错、指出 AI 味、补术语或指令更新 Skill 时按三层路由沉淀：

| 层级 | 写入位置 | 规则 |
| :--- | :--- | :--- |
| 跨论文通用教训 | `references/evolution-log.md` | 查重合并（防膨胀） |
| AUV / SLAM / 认知术语 | `references/terminology-auv-slam.md` 或 `references/terminology-cognitive-mapping.md` | 核查原文，按 7 字段模板录入 |
| 单篇私有术语与禁词 | 当前项目根目录 `CONTEXT.md` | 严禁写入公开 Skill |

* **权威优先级**：`项目 CONTEXT.md` > `强相关领域原文` > `Skill 术语表`。
* **7 字段模板**：`英文术语 → 推荐中文 → 定义对象 → 数学/数据结构对应 → 成立条件 → 论文用例 → 不应混用的邻近概念`。

---

## 自动线索扫描器与审计登记表

零第三方依赖 Python 标准库扫描器（`scripts/scan_defensive_cues.py`），支持 **`.tex`**、**`.md`** 与 **`.docx`**：

```bash
python scripts/scan_defensive_cues.py manuscript.tex --out defensive-writing-candidates.csv
```

同命令支持 `.md` 与 `.docx`。自动递归跟踪 LaTeX 的 `\input`/`\include` 子文件（带循环引用防护），剥离引用/标签/链接参数，跳过 LaTeX 注释（`%`，保留 `\%`）与公式/代码环境、Markdown frontmatter/表格分隔线/代码与数学块、Word 删除修订（并自动追踪标题文字填入 `section` 列），定位中英文 `D1–D4`、`D6`、禁用 AI 套话（含 LaTeX `---`）及空泛/泛化术语。

> **10 列词法初筛 vs. 15 列正式审计表**：脚本仅输出 10 列初筛线索（每行恒标 `REVIEW_REQUIRED`，命中数不可作质量指标）；`D5`/`D7`/`D8` 等结构问题与 `K1–K4` 承重限定须通读全文人工判定后，综合录入 15 列 `assets/defensive-writing-audit-template.csv`。配套回归测试位于 `scripts/test_scan_defensive_cues.py`。

---

## 仓库结构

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

* `SKILL.md` 与 `agents/`：模式 A/B/C 总控路由、停止规则与元数据。
* `references/`（行文、护栏、审校）：发布会与零冗余规则、AUV 防火墙、`D1–D8 / K1–K4`、`A–E` 断点修复与工科回归。
* `references/`（术语与进化）：领域术语底库、7 字段与 `CONTEXT.md` 协议及 RSI 进化记录本。
* `scripts/` 与 `assets/`：中英文 `.tex`/`.md`/`.docx` 线索扫描器与审计 CSV 模板。

---

## 安装与调用

```bash
# macOS / Linux
git clone https://github.com/Chi-hong22/auv-paper-writing.git ~/.codex/skills/auv-paper-writing
```

```powershell
# Windows (PowerShell)
git clone https://github.com/Chi-hong22/auv-paper-writing.git "$env:USERPROFILE\.codex\skills\auv-paper-writing"
```

重启 Agent 后以 `auv-paper-writing` 或 `$auv-paper-writing` 调用。

---

## 调用示例

**1. 撰写与双版本输出（模式 A）**
```text
请使用 $auv-paper-writing 撰写我这篇 AUV 测深 SLAM 论文的摘要与引言科学问题。先读项目 CONTEXT.md，列每段新增信息骨架，再依次输出“版本一：直白简洁学术版”与“版本二：学术故事包装版”，不得突破证据上限。
```

**2. 全稿只读诊断与修订（模式 B）**
```text
请使用 $auv-paper-writing 对 manuscript.tex 做全稿只读诊断（先不改稿）。用 scripts/scan_defensive_cues.py 预筛，建 Phase 0 契约，按 D1–D8 / K1–K4 分类并显式标出 KEEP 与 A–E 断点；确认后再执行 Phase 2–3。
```

**3. RSI 反馈与术语更新（模式 C）**
```text
请使用 $auv-paper-writing（模式 C）：把本轮通用教训合并写入 references/evolution-log.md；将核查原文后的术语按 7 字段模板加入 references/terminology-auv-slam.md；本篇论文专属缩写与禁词只写入项目 CONTEXT.md。
```

---

## 适用边界与负责任使用

* **适合**：AUV/海洋机器人/SLAM 中英文论文（`.tex`、`.md`、`.docx`）起草、继承性外科打磨与可审计修订。通用证据与行文框架适用全水下机器人领域，当前内置词表与案例重点深耕测深 SLAM、退化感知与鲁棒后端、成像声呐 SLAM 及空间认知建图，其他子方向随实战经模式 C 沉淀扩展。
* **不适合**：替代文献检索、编造引文或数据、盲目删限定词、未经授权大改全文，或将未发表私有细节写入公开仓。作者须自行核验数据、公式、引文与主张，并遵守期刊 AI 披露规定。

---

## 致谢与许可证

本仓库基于 MIT 协议上游项目 [`lensback940701/Evidence-Bound-Press-Conference-Revision-Skill`](https://github.com/lensback940701/Evidence-Bound-Press-Conference-Revision-Skill)（Copyright © 2026 `lensback940701`）演进而来，致谢原作者提出的发布会式修订框架、`D1–D8 / K1–K4` 分类、三问测试及 `REVIEW_REQUIRED` 线索扫描设计。

采用 [MIT License](LICENSE) 开源。

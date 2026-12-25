import csv
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zipfile

from scan_defensive_cues import scan_file


class ScanDefensiveCuesTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def test_tex_em_dash_in_prose_only(self):
        path = self.write(
            "paper.tex",
            r"""The estimate---under this assumption---converges.

The interval is 10--20; these are four----and five-----hyphens.

\begin{align*}
a --- b
\end{align*}
\begin{verbatim}
code --- sample
\end{verbatim}
\begin{math}a --- b\end{math}
\[a --- b\]
$$a --- b$$
The inline terms are $a --- b$ and \(c --- d\).

\cite{a---b}\label{c---d} The bound---under these conditions---holds.
""",
        )
        rows = scan_file(path)
        self.assertEqual(
            [(row["location_id"], row["pattern_code"], row["cue_or_trigger"]) for row in rows],
            [("L001", "AI_prohibited_rhetoric", "---")] * 2
            + [("L016", "AI_prohibited_rhetoric", "---")] * 2,
        )

    def test_tex_ignores_command_arguments_but_keeps_link_text(self):
        excluded = (
            r"\cite[unfortunately][see {possibly}---]{pivotal---ref}",
            r"\citep[unfortunately]{pivotal---ref}",
            r"\citet[unfortunately]{pivotal---ref}",
            r"\ref{unfortunately---ref}",
            r"\eqref{unfortunately---ref}",
            r"\autoref{unfortunately---ref}",
            r"\label{unfortunately---ref}",
            r"\url{https://example.org/pivotal---ref}",
            r"\url{https://example.org/pivotal---ref%20name}",
        )
        for command in excluded:
            with self.subTest(command=command):
                path = self.write("paper.tex", f"{command} Evidence is available.")
                self.assertEqual(scan_file(path), [])

        link = r"\href{https://example.org/{pivotal---ref}%20name}{unfortunately, the bound changed}"
        rows = scan_file(self.write("paper.tex", link + " % unfortunately---commented out"))
        self.assertEqual([row["cue_or_trigger"] for row in rows], ["unfortunately"])
        self.assertEqual(rows[0]["candidate_text"], link)
        path = self.write("paper.tex", "\\citep[unfortunately\n---]{pivotal---ref}")
        self.assertEqual(scan_file(path), [])

    def test_tex_inputs_and_includes_follow_section_and_resolve_paths(self):
        path = self.write(
            "main.tex",
            r"""\documentclass{article}
\begin{document}
\section{Introduction}
Unfortunately, this is the main text.
\input{sections/intro}
Unfortunately, this text follows the child.
\input{./sections/intro.tex}
% \input{commented}
\input{missing}
Unfortunately, scanning continues after the missing file.
\end{document}
""",
        )
        self.write(
            "sections/intro.tex",
            r"""Unfortunately, this text inherits the main heading.
\include{methods}
\include{shared/more.tex}
Unfortunately, this text follows the nested child.
""",
        )
        self.write(
            "sections/methods.tex",
            r"""\subsection{Methods}
Unfortunately, this is the local child.
\input{../main}
""",
        )
        self.write("methods.tex", r"\section{This fallback should remain unused}")
        self.write("shared/more.tex", "Unfortunately, this is the root-relative child.")
        self.write("commented.tex", "Unfortunately, this is commented out.")
        stderr = StringIO()
        with redirect_stderr(stderr):
            rows = scan_file(path)
        self.assertEqual(
            [(row["location_id"], row["section"]) for row in rows],
            [
                ("L004", "section: Introduction"),
                ("sections/intro.tex:L001", "section: Introduction"),
                ("sections/methods.tex:L002", "subsection: Methods"),
                ("shared/more.tex:L001", "subsection: Methods"),
                ("sections/intro.tex:L004", "subsection: Methods"),
                ("L006", "subsection: Methods"),
                ("L010", "subsection: Methods"),
            ],
        )
        warnings = stderr.getvalue().splitlines()
        self.assertEqual(len(warnings), 1)
        self.assertIn("missing", warnings[0])

    def test_markdown_dashes_and_inline_math(self):
        path = self.write(
            "paper.md",
            r"""# Results
| Metric | Value |
| --- | :--- |
| Error | 3 |
--- | :---:
| --- | :- |

---

> ---

The inline formula is $a \approx b$ or $a --- b$.

水深变化——见图 2。
""",
        )
        self.assertEqual(
            [(row["location_id"], row["cue_or_trigger"]) for row in scan_file(path)],
            [("L014", "——")],
        )

    def test_docx_title_text_updates_section_and_deletions_are_ignored(self):
        path = self.root / "paper.docx"
        word_ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(
                "[Content_Types].xml",
                '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                '<Override PartName="/word/document.xml" '
                'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                "</Types>",
            )
            archive.writestr(
                "_rels/.rels",
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Target="word/document.xml" '
                'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"/>'
                "</Relationships>",
            )
            archive.writestr(
                "word/document.xml",
                f"""<w:document xmlns:w="{word_ns}"><w:body>
                <w:p><w:pPr><w:pStyle w:val="BodyText"/></w:pPr>
                    <w:r><w:t>Unfortunately, the introduction changed.</w:t></w:r></w:p>
                <w:p><w:pPr><w:pStyle w:val="hEaDiNg1"/></w:pPr>
                    <w:r><w:t>Field</w:t><w:tab/><w:t>results</w:t></w:r>
                    <w:del w:id="1" w:author="Reviewer"><w:r><w:delText> Obsolete</w:delText></w:r></w:del></w:p>
                <w:p><w:r><w:t>Unfortunately, the bound changed.</w:t></w:r>
                    <w:del w:id="2" w:author="Reviewer"><w:r><w:t> pivotal</w:t></w:r></w:del></w:p>
                <w:p><w:pPr><w:pStyle w:val="TitleAppendix"/></w:pPr>
                    <w:r><w:t>Appendix</w:t></w:r></w:p>
                <w:p><w:r><w:t>Unfortunately, the appendix changed.</w:t></w:r></w:p>
                <w:p><w:pPr><w:pStyle w:val="自定义标题2"/></w:pPr>
                    <w:r><w:t>补充实验</w:t></w:r></w:p>
                <w:p><w:r><w:t>遗憾的是，误差增大。</w:t></w:r></w:p>
                </w:body></w:document>""",
            )
        rows = scan_file(path)
        self.assertEqual(
            [(row["location_id"], row["section"]) for row in rows],
            [("P001", "BodyText"), ("P003", "Field results"), ("P005", "Appendix"), ("P007", "补充实验")],
        )
        self.assertEqual(rows[1]["candidate_text"], "Unfortunately, the bound changed.")

    def test_self_deprecation_requires_own_subject_for_failure(self):
        path = self.write(
            "paper.md",
            "GICP SLAM was unable to converge.\n\nBoW fails to relocalize.\n\n"
            "Our method fails to converge.\n\nThe proposed system remains unable to converge.\n\n"
            "We were unable to converge.\n\nWe failed to converge.\n\n遗憾的是，误差增大。\n",
        )
        self.assertEqual(
            [(row["location_id"], row["pattern_code"]) for row in scan_file(path)],
            [(f"L{line:03d}", "D1_self_deprecation") for line in (5, 7, 9, 11, 13)],
        )

    def test_may_dates_are_not_hedges(self):
        path = self.write(
            "paper.md",
            "4 May 2026; 25 May 2026.\n\nMay 2026; May 14, 2026.\n\n"
            "May 2026; the system could converge.\n\n"
            "The system could converge in May 2026.\n\n"
            "The system in Table 4 may converge, potentially with fewer iterations.\n",
        )
        self.assertEqual(
            [(row["location_id"], row["pattern_code"]) for row in scan_file(path)],
            [("L009", "D3_hedge_cluster")],
        )

    def test_work_log_requires_trial_language(self):
        path = self.write(
            "paper.md",
            "We first query the index.\n\nThe pose was initially estimated from dead reckoning.\n\n"
            "We first tried the baseline.\n\nWe initially explored a different method.\n\n"
            "We then tried another approach.\n\n随后尝试了另一种方法。\n",
        )
        self.assertEqual(
            [(row["location_id"], row["pattern_code"]) for row in scan_file(path)],
            [(f"L{line:03d}", "D4_work_log") for line in (5, 7, 9, 11)],
        )

    def test_ai_rhetoric_cues_include_connectors_structure_and_code_flow(self):
        positive = self.write(
            "ai-positive.md",
            "具体而言，归根结底，据此，得益于此，大致可分为两类。"
            "其一先比较路线。其二再分析缺口。其三总结。"
            "系统调用，系统先初始化，系统随后刷新缓存，拒收，回退至上一状态，按序执行，"
            "获准入图、并入图、入图前、直接入图。\n",
        )
        rows = scan_file(positive)
        expected = {
            "具体而言", "归根结底", "据此", "得益于此", "大致可分为两类",
            "其一先比较路线。其二", "系统调用", "系统先", "系统随后", "刷新缓存",
            "拒收", "回退至", "按序执行",
        }
        self.assertTrue(expected.issubset({row["cue_or_trigger"] for row in rows}))
        self.assertEqual({row["pattern_code"] for row in rows}, {"AI_prohibited_rhetoric"})
        self.assertEqual(
            sum(row["cue_or_trigger"] == "入图" for row in rows),
            4,
        )

        negative = self.write(
            "ai-negative.md",
            "引入图优化。纳入位姿图。写入图 2。输入图像。进入图模型。\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_evo_026_empty_elevation_phrases_are_flagged(self):
        positive = self.write(
            "evo-026-positive.md",
            "该方法有效支撑了水深插值。几何保真度达到预期。"
            "该结果为后续匹配提供了基础。\n",
        )
        rows = scan_file(positive)
        self.assertEqual(
            {row["cue_or_trigger"] for row in rows},
            {"有效支撑了", "几何保真度", "为后续匹配提供了基础"},
        )
        self.assertEqual({row["pattern_code"] for row in rows}, {"AI_prohibited_rhetoric"})

    def test_strip_submap_term_is_flagged(self):
        positive = self.write("strip-submap-positive.md", "条带子地图用于局部配准。\n")
        self.assertEqual(
            [(row["pattern_code"], row["cue_or_trigger"]) for row in scan_file(positive)],
            [("Vague_or_drifted_term", "条带子地图")],
        )

    def test_evo_013_parenthetical_cues_preserve_standard_abbreviations(self):
        positive = self.write(
            "evo-013-positive.md",
            "（待绘制）(待绘制)（最高降低 40%）（最高提升 20%）"
            "（最高减少 8%）（最高改善 5%）。\n",
        )
        self.assertEqual(
            [row["cue_or_trigger"] for row in scan_file(positive)],
            [
                "（待绘制）", "(待绘制)", "（最高降低 40%）", "（最高提升 20%）",
                "（最高减少 8%）", "（最高改善 5%）",
            ],
        )

        negative = self.write(
            "evo-013-negative.md",
            "自主水下航行器（AUV）也可写作 (AUV)。\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_evo_014_and_evo_017_ai_rhetoric_cues_and_symbol_guard(self):
        positive = self.write(
            "evo-014-positive.md",
            "对于情形 2 与情形 3，方作为起点，另须检验介入步数。\n\n"
            "系统完成收敛。记阈值 A 与阈值 B 分别为 τ1 与 τ2。\n\n"
            "实际作业中多采用该方案，主流手段包括粗配准；这是一种新思路，"
            "具体指标包括误差和耗时。\n",
        )
        self.assertEqual(
            [row["cue_or_trigger"] for row in scan_file(positive)],
            [
                "对于情形 2 与情形 3", "方作为", "另须检验", "介入步数",
                "记阈值 A 与阈值 B 分别为", "实际作业中多采用", "主流手段",
                "新思路", "具体指标包括",
            ],
        )

        negative = self.write(
            "evo-014-negative.md",
            "由式（1）可知，其中，记阈值分别为 τ1 与 τ2；另有自主水下航行器（AUV）。\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_vague_or_drifted_terms_are_specific(self):
        positive = self.write(
            "terms-positive.md",
            "局部子地图、参考子地图、参考点云、离散目标边界、独立保存、按需利用、职责解耦、串联互补。"
            "扣除均值、扣除水深、扣除局部平均水深、扣除子地图平均水深。\n",
        )
        rows = scan_file(positive)
        expected = {
            "局部子地图", "参考子地图", "参考点云", "离散目标边界", "独立保存", "按需利用",
            "职责解耦", "串联互补", "扣除均值", "扣除水深", "扣除局部平均水深",
            "扣除子地图平均水深",
        }
        self.assertEqual({row["cue_or_trigger"] for row in rows}, expected)
        self.assertEqual({row["pattern_code"] for row in rows}, {"Vague_or_drifted_term"})

        negative = self.write(
            "terms-negative.md",
            "减去子地图平均水深，源点云，目标子地图。\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_avoided_english_terms_are_case_insensitive_and_specific(self):
        terms = (
            "point-cloud registration", "terrain registration", "relative-pose",
            "root-mean-square error", "dead-reckoning", "sea-trial", "inter-ping",
            "ping-indexed", "per-ping", "query submaps", "edge overlap", "occupied-grid",
            "flat seafloor", "slope toe", "active backtracking", "demeaned",
            "replay experiments", "zero-direct-overlap", "uniform fixed diagonal covariance",
            "trajectory localization RMSE",
        )
        positive = self.write(
            "avoided-english-terms-positive.md",
            "; ".join(terms) + "\n" + "; ".join(term.title() for term in terms) + "\n",
        )
        rows = scan_file(positive)
        expected = set(terms) | {term.title() for term in terms}
        self.assertEqual({row["cue_or_trigger"] for row in rows}, expected)
        self.assertEqual({row["pattern_code"] for row in rows}, {"Vague_or_drifted_term"})

        negative = self.write(
            "avoided-english-terms-negative.md",
            "point cloud registration; submap registration; relative pose; "
            "root mean square error; dead reckoning; sea trial datasets; field datasets; "
            "overlap between consecutive pings; zero mean; 2D occupancy grid; flat terrain; "
            "flat seabed; cross-track; cross-correlation; self-overlap; "
            "fixed diagonal covariance; actively revisiting.\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_evo_014_and_evo_016_drifted_terms_keep_false_positive_guards(self):
        positive = self.write(
            "evo-016-positive.md",
            "消漂、补盲、抑偏、反升、补强、漏并、有效格、原地精配准、硬上限、压低、压至、"
            "约束成环。标量匹配分、最优场景、地形签名、候选召回、召回候选、检索召回、"
            "候选提名、提名候选、成员归并得分。\n",
        )
        self.assertEqual(
            {row["cue_or_trigger"] for row in scan_file(positive)},
            {
                "消漂", "补盲", "抑偏", "反升", "补强", "漏并", "有效格", "原地精配准",
                "硬上限", "压低", "压至", "成环", "标量匹配分", "最优场景", "地形签名",
                "候选召回", "召回候选", "检索召回", "候选提名", "提名候选", "归并",
            },
        )

        negative = self.write(
            "evo-016-negative.md",
            "召回率、形成环路、构成环路、形成闭环与归并排序。\n",
        )
        self.assertEqual(scan_file(negative), [])

    def test_cli_csv_header_and_disposition(self):
        path = self.write("paper.md", "# Results\nUnfortunately, the bound changed.\n")
        out = self.root / "audit.csv"
        script = Path(__file__).with_name("scan_defensive_cues.py")
        result = subprocess.run(
            [sys.executable, str(script), str(path), "--out", str(out)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        with out.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            self.assertEqual(
                reader.fieldnames,
                [
                    "issue_id", "location_id", "section", "reference_like", "pattern_code",
                    "cue_or_trigger", "candidate_text", "provisional_disposition",
                    "integrity_note", "reviewer_decision",
                ],
            )
            rows = list(reader)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["section"], "# Results")
        self.assertEqual(rows[0]["cue_or_trigger"], "Unfortunately")
        self.assertEqual(rows[0]["provisional_disposition"], "REVIEW_REQUIRED")


if __name__ == "__main__":
    unittest.main()

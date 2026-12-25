#!/usr/bin/env python3
"""Create a candidate register from a TEX, MD, or DOCX manuscript without making editorial decisions.

The output is a cue list, not a diagnosis. Review every row in paragraph and
source context before assigning KEEP, TIGHTEN, REFRAME, RELOCATE, CUT, or QUERY.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from os.path import relpath
from pathlib import Path
import re
import sys
from typing import Generator, Iterator
from xml.etree import ElementTree as ET
import zipfile


W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

SUPPORTED_SUFFIXES = {".tex", ".md", ".docx"}

NON_FORMULA_SYMBOLS = {"≈", "→", "≠", "---"}

TEX_CODE_ENVS = {
    "verbatim",
    "verbatim*",
    "Verbatim",
    "Verbatim*",
    "lstlisting",
    "lstlisting*",
    "minted",
    "minted*",
    "alltt",
}

TEX_SKIP_ENVS = TEX_CODE_ENVS | {
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "flalign",
    "flalign*",
    "alignat",
    "alignat*",
    "eqnarray",
    "eqnarray*",
    "math",
    "displaymath",
    "aligned",
    "alignedat",
    "gathered",
    "split",
    "comment",
}

TEX_STRUCTURE_RE = re.compile(
    r"\\(?:(?P<level>section|subsection|subsubsection)\*?(?:\[[^\]]*\])?"
    r"\{(?P<title>(?:[^{}]|\{[^{}]*\})*)\}|(?:input|include)\s*\{(?P<target>[^{}]+)\})"
)
TEX_BEGIN_ENV_RE = re.compile(r"\\begin\{([A-Za-z]+\*?)\}")
TEX_NON_PROSE_COMMAND_RE = re.compile(r"\\(?:cite[pt]?\*?|(?:eq|auto)?ref|label|url|href)(?![A-Za-z])\s*")
TEX_URL_COMMAND_RE = re.compile(r"\\(?:url|href)(?![A-Za-z])\s*")
MD_HEADING_RE = re.compile(r"^\s*(#{1,6})\s+(.+?)\s*#*\s*$")
MD_FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})")
MD_HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")
MD_TABLE_SEPARATOR_RE = re.compile(r"\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*")
MD_LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
MD_BLOCKQUOTE_RE = re.compile(r"^\s*(?:>\s*)+")

ENGLISH_HEDGE = (
    r"\b(?:may(?!\s+\d)|might|could|perhaps|possibly|potentially|"
    r"appears?\s+to|tends?\s+to|suggest(?:s|ed)?)\b"
)

# Each pattern code maps to one or more compiled regexes so long-span structural
# patterns do not shadow shorter cues inside the same clause.
CUE_PATTERNS: dict[str, tuple[re.Pattern[str], ...]] = {
    "D1_self_deprecation": (
        re.compile(
            r"\b(?:regrettably|unfortunately|sadly|merely|falls?\s+short|"
            r"lags?\s+behind|cannot\s+(?:match|support|show|demonstrate)|"
            r"(?:our|the\s+proposed|this)\s+(?:method|approach|framework|system|algorithm|model|work|paper)"
            r"\s+(?:still\s+)?(?:fails?\s+to|(?:is|was|remains?)\s+unable\s+to)|"
            r"we\s+(?:(?:are|were)\s+unable\s+to|fail(?:ed)?\s+to))\b|"
            r"(?:遗憾的是|仅仅|仍明显落后|存在严重不足|能力有限|十分有限)",
            re.IGNORECASE,
        ),
    ),
    "D2_preemptive_defence": (
        re.compile(
            r"\b(?:we\s+do\s+not\s+claim|this\s+(?:article|paper|study)\s+does\s+not|"
            r"it\s+should\s+be\s+noted|this\s+is\s+not\s+to\s+say|one\s+might\s+object|"
            r"not\s+intended\s+to|not\s+designed\s+to)\b|"
            r"(?:本文并不声称|我们并不声称|本文并不主张|本文不是要证明|这并不意味着|"
            r"需要说明的是|需要指出的是)",
            re.IGNORECASE,
        ),
    ),
    "D3_hedge_cluster": (
        re.compile(
            rf"{ENGLISH_HEDGE}[\w,;:\-\s]{{0,72}}?{ENGLISH_HEDGE}|"
            r"(?:可能|或许|在一定程度上|某种程度上|初步表明|似乎)[^。！？；\n]{0,36}?"
            r"(?:可能|或许|在一定程度上|某种程度上|初步表明|似乎)",
            re.IGNORECASE,
        ),
    ),
    "D4_work_log": (
        re.compile(
            r"\b(?:we\s+(?:first|initially)\s+(?:tried|attempted|tested|experimented|explored|considered)|"
            r"then\s+tried|later\s+tried|eventually\s+found|"
            r"after\s+several\s+attempts)\b|"
            r"(?:经过多次尝试|我们先|随后尝试|后来发现|最终改为)",
            re.IGNORECASE,
        ),
    ),
    "D6_comparison_concession": (
        re.compile(
            r"\b(?:does\s+not\s+outperform|weaker\s+than|outperformed\s+by|"
            r"cannot\s+compete|performs?\s+worse)\b|"
            r"(?:本文弱于|性能下降|明显落后|效果有限|未能超过)",
            re.IGNORECASE,
        ),
    ),
    "AI_prohibited_rhetoric": (
        re.compile(
            r"(?:由此[，,]?\s*如何|其根源在于|究其原因|事实上|值得注意的是|综合而言|"
            r"不难发现|至关重要|深远影响|具体而言|归根结底|据此|得益于此|"
            r"大致可分为[两三四五六七八九十\d]+类|系统调用|系统(?:先|随后)|"
            r"刷新[^。！？；\n]{0,12}?缓存|拒收|回退至|按序执行|"
            r"(?<![引写纳加嵌插载编进输读导画列])入图|——|—|[≈→≠])|(?<!-)-{3}(?!-)|"
            r"\b(?:it\s+is\s+worth\s+noting|delve(?:s|d|ing)?|underscore(?:s|d|ing)?|"
            r"pivotal|tapestry|seamless(?:ly)?)\b",
            re.IGNORECASE,
        ),
        re.compile(
            r"首先[^\n]{0,160}?其次|其一[^\n]{1,120}?其二|"
            r"不(?:只是?|是)[^。！？\n]{1,30}而是|"
            r"\bFirst,\s+[^\n]{0,160}?\bThen,\s+[^\n]{0,160}?\bFinally\b",
            re.IGNORECASE,
        ),
        re.compile(
            r"[（(]待绘制[）)]|（最高(?:降低|提升|减少|改善)[^）\n]{1,12}）"
        ),
        re.compile(
            r"对于情形\s*[0-9一二三四五]\s*(?:与|和|、)\s*情形\s*[0-9一二三四五]|"
            r"方作为|另须检验|介入步数|"
            r"(?:^|(?<=[。！？；\n]))记[^。！？；\n]{1,30}分别为"
        ),
        re.compile(r"实际作业中多采用|主流手段|新思路|具体指标包括"),
        re.compile(r"有效支撑了|几何保真度|为后续[^。！？；\n]{0,12}?提供了基础"),
    ),
    "Vague_or_drifted_term": (
        re.compile(
            r"(?:历史测深观测|历史观测|观测组织|观测复用|跨测线观测|"
            r"高质量认知建图|使地图更智能|大幅提升鲁棒性|显著增强智能|"
            r"局部子地图|参考子地图|条带子地图|参考点云|离散目标边界|独立保存|按需利用|职责解耦|串联互补|"
            r"消漂|补盲|抑偏|反升|补强|漏并|有效格|原地精配准|硬上限|压低|压至|"
            r"(?<![形构组])成环(?!路)|"
            r"标量匹配分|最优场景|地形签名|候选召回|召回候选|检索召回|候选提名|提名候选|"
            r"归并(?!排序)|"
            r"扣除(?:局部|子地图)?(?:平均)?(?:水深|均值))"
        ),
        re.compile(
            r"\b(?:point-cloud\s+registration|terrain\s+registration|relative-pose|"
            r"root-mean-square\s+error|dead-reckoning|sea-trial|inter-ping|ping-indexed|"
            r"per-ping|query\s+submaps?|edge\s+overlap|occupied-grid|flat\s+seafloor|"
            r"slope\s+toe|active\s+backtracking|demeaned|replay\s+experiments?|"
            r"zero-direct-overlap|uniform\s+fixed\s+diagonal\s+covariance|"
            r"trajectory\s+localization\s+RMSE)\b",
            re.IGNORECASE,
        ),
    ),
}


def is_cjk(ch: str) -> bool:
    code = ord(ch)
    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x3000 <= code <= 0x303F
        or 0xFF00 <= code <= 0xFFEF
    )


def join_lines(parts: list[str]) -> str:
    if not parts:
        return ""
    merged = parts[0]
    for part in parts[1:]:
        if not part:
            continue
        if merged and (is_cjk(merged[-1]) or is_cjk(part[0])):
            merged += part
        else:
            merged += " " + part
    return merged


def is_escaped(text: str, pos: int) -> bool:
    backslashes = 0
    idx = pos - 1
    while idx >= 0 and text[idx] == "\\":
        backslashes += 1
        idx -= 1
    return (backslashes % 2) == 1


def strip_tex_comment(line: str) -> str:
    """Strip unescaped % comments while preserving escaped \\%."""
    if "%" not in line:
        return line
    for idx, ch in enumerate(_mask_tex_commands(line, TEX_URL_COMMAND_RE)):
        if ch == "%" and not is_escaped(line, idx):
            return line[:idx]
    return line


def find_unescaped(text: str, token: str, start: int = 0) -> int:
    pos = start
    while True:
        idx = text.find(token, pos)
        if idx == -1:
            return -1
        if not is_escaped(text, idx):
            return idx
        pos = idx + 1


def visible_word_elements(element: ET.Element) -> Iterator[ET.Element]:
    if element.tag != W_NS + "del":
        yield element
        for child in element:
            yield from visible_word_elements(child)


def paragraph_text(paragraph: ET.Element) -> str:
    """Return visible Word text, excluding deletion text in tracked documents."""
    parts = []
    for node in visible_word_elements(paragraph):
        if node.tag == W_NS + "t":
            parts.append(node.text or "")
        elif node.tag in (W_NS + "tab", W_NS + "br", W_NS + "cr"):
            parts.append(" ")
    return "".join(parts).strip()


def paragraph_style(paragraph: ET.Element) -> str:
    ppr = paragraph.find(W_NS + "pPr")
    if ppr is None:
        return ""
    style = ppr.find(W_NS + "pStyle")
    return "" if style is None else style.get(W_NS + "val", "")


def reference_like(text: str) -> str:
    """Flag a likely bibliography entry without suppressing it automatically."""
    compact = " ".join(text.split())
    looks_like_entry = bool(
        re.match(r"^[A-Z][A-Za-z'’\-]+, .{0,180}\b(?:18|19|20)\d{2}\. ", compact)
        or re.match(r"^\[\d+\]\s+.{0,180}\b(?:18|19|20)\d{2}\b", compact)
        or compact.startswith(r"\bibitem")
    )
    return "yes" if looks_like_entry else "no"


def iter_docx_paragraphs(docx_path: Path) -> Iterator[tuple[str, str, str]]:
    with zipfile.ZipFile(docx_path) as archive:
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    current_section = ""
    paragraphs = (node for node in visible_word_elements(root) if node.tag == W_NS + "p")
    for index, paragraph in enumerate(paragraphs, start=1):
        text = paragraph_text(paragraph)
        if text:
            style = paragraph_style(paragraph)
            if style.lower().startswith(("heading", "title")) or "标题" in style:
                current_section = " ".join(text.split())
            yield f"P{index:03d}", current_section or style, text


def _tex_argument_end(text: str, start: int) -> int:
    """Find the end of a brace or bracket group, excluding escaped delimiters."""
    closers = ["}" if text[start] == "{" else "]"]
    for index in range(start + 1, len(text)):
        ch = text[index]
        if ch not in "{}[]" or is_escaped(text, index):
            continue
        if ch == closers[-1]:
            closers.pop()
            if not closers:
                return index + 1
        elif ch == "{":
            closers.append("}")
        elif ch == "[" and closers[-1] == "]":
            closers.append("]")
    return start


def _mask_tex_commands(text: str, commands: re.Pattern[str] = TEX_NON_PROSE_COMMAND_RE) -> str:
    """Mask non-prose arguments while keeping offsets into the original text."""
    parts: list[str] = []
    cursor = 0
    for match in commands.finditer(text):
        if match.start() < cursor or is_escaped(text, match.start()):
            continue
        end = match.end()
        while end < len(text) and text[end] == "[":
            next_end = _tex_argument_end(text, end)
            if next_end == end:
                break
            end = next_end
            while end < len(text) and text[end].isspace():
                end += 1
        if end < len(text) and text[end] == "{":
            end = _tex_argument_end(text, end)
            parts.extend((text[cursor : match.start()], "\0" * (end - match.start())))
            cursor = end
    return "".join(parts) + text[cursor:]


def _find_next_tex_skip_opener(text: str) -> tuple[int, int, str, str] | None:
    """Return (start, end, kind, closer) for the earliest skip-block opener on this line."""
    candidates: list[tuple[int, int, str, str]] = []

    for match in TEX_BEGIN_ENV_RE.finditer(text):
        env_name = match.group(1)
        if env_name in TEX_SKIP_ENVS and not is_escaped(text, match.start()):
            kind = "code_env" if env_name in TEX_CODE_ENVS else "env"
            candidates.append((match.start(), match.end(), kind, f"\\end{{{env_name}}}"))
            break

    bracket_idx = find_unescaped(text, r"\[")
    if bracket_idx != -1:
        candidates.append((bracket_idx, bracket_idx + 2, "math", r"\]"))

    dollar_idx = find_unescaped(text, "$$")
    if dollar_idx != -1:
        candidates.append((dollar_idx, dollar_idx + 2, "math", "$$"))

    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0])
    return candidates[0]


def iter_tex_paragraphs(tex_path: Path) -> Iterator[tuple[str, str, str]]:
    tex_path = tex_path.resolve()
    yield from _iter_tex_file(tex_path, tex_path.parent, set(), "")


def _iter_tex_file(
    tex_path: Path, root_dir: Path, visited: set[Path], current_section: str
) -> Generator[tuple[str, str, str], None, str]:
    location_prefix = Path(relpath(tex_path, root_dir)).as_posix() + ":" if visited else ""
    visited.add(tex_path)
    lines = tex_path.read_text(encoding="utf-8-sig").splitlines()
    has_begin_doc = any(
        r"\begin{document}" in strip_tex_comment(line) for line in lines
    )

    in_body = not has_begin_doc
    skip_closer: str | None = None
    skip_is_raw = False
    buf_lines: list[str] = []
    buf_start_line: int | None = None

    def flush() -> tuple[str, str, str] | None:
        nonlocal buf_lines, buf_start_line
        if not buf_lines or buf_start_line is None:
            buf_lines = []
            buf_start_line = None
            return None
        text = join_lines(buf_lines).strip()
        loc = f"{location_prefix}L{buf_start_line:03d}"
        buf_lines = []
        buf_start_line = None
        if not text:
            return None
        return loc, current_section, text

    def append_prose(text: str, line_no: int) -> None:
        nonlocal buf_start_line
        if text.strip():
            if buf_start_line is None:
                buf_start_line = line_no
            buf_lines.append(text.strip())

    def scan_line(text: str, line_no: int) -> Iterator[tuple[str, str, str]]:
        nonlocal current_section
        masked = _mask_tex_commands(text)
        inline_math = ignored_symbol_spans(masked, ".tex")
        start = 0
        for match in TEX_STRUCTURE_RE.finditer(masked):
            if is_escaped(text, match.start()) or inside_spans(match.start(), match.end(), inline_math):
                continue

            append_prose(text[start : match.start()], line_no)
            flushed = flush()
            if flushed:
                yield flushed
            start = match.end()

            if match.group("level"):
                title = text[match.start("title") : match.end("title")].strip()
                current_section = f"{match.group('level')}: {title}"
                continue

            target = Path(text[match.start("target") : match.end("target")].strip())
            if target.suffix.lower() != ".tex":
                target = Path(f"{target}.tex")
            child = tex_path.parent / target
            if not child.is_file():
                child = root_dir / target
            if not child.is_file():
                print(f"{location_prefix}L{line_no:03d}: missing TeX file {target.as_posix()}", file=sys.stderr)
                continue
            child = child.resolve()
            if child not in visited:
                current_section = yield from _iter_tex_file(child, root_dir, visited, current_section)

        append_prose(text[start:], line_no)

    for line_no, raw_line in enumerate(lines, start=1):
        code_line = strip_tex_comment(raw_line)

        if not in_body:
            begin_idx = code_line.find(r"\begin{document}")
            if begin_idx == -1:
                continue
            in_body = True
            code_line = code_line[begin_idx + len(r"\begin{document}") :]
            if not code_line.strip():
                continue

        end_doc_idx = code_line.find(r"\end{document}")
        reached_end_doc = end_doc_idx != -1
        if reached_end_doc:
            code_line = code_line[:end_doc_idx]

        # If currently inside a skipped environment or display math block.
        if skip_closer is not None:
            search_line = raw_line if skip_is_raw else code_line
            closer_idx = find_unescaped(search_line, skip_closer)
            if closer_idx == -1:
                if reached_end_doc and not skip_is_raw:
                    break
                continue
            trailing_raw = search_line[closer_idx + len(skip_closer) :]
            code_line = strip_tex_comment(trailing_raw) if skip_is_raw else trailing_raw
            skip_closer = None
            skip_is_raw = False
            if not code_line.strip():
                if reached_end_doc:
                    break
                continue

        # A truly blank line ends the paragraph; a comment-only line does not.
        if not raw_line.strip():
            flushed = flush()
            if flushed:
                yield flushed
            if reached_end_doc:
                break
            continue

        if not code_line.strip():
            if reached_end_doc:
                flushed = flush()
                if flushed:
                    yield flushed
                break
            continue

        # Strip any skipped environments / display math blocks starting on this line.
        remaining = code_line
        while remaining:
            opener = _find_next_tex_skip_opener(_mask_tex_commands(remaining))
            if opener is None:
                break
            start_idx, end_idx, kind, closer = opener
            yield from scan_line(remaining[:start_idx], line_no)
            flushed = flush()
            if flushed:
                yield flushed

            after_open = remaining[end_idx:]
            closer_idx = find_unescaped(after_open, closer)
            if closer_idx == -1:
                skip_closer = closer
                skip_is_raw = kind == "code_env"
                remaining = ""
                break
            remaining = after_open[closer_idx + len(closer) :]

        yield from scan_line(remaining, line_no)

        if reached_end_doc:
            flushed = flush()
            if flushed:
                yield flushed
            break

    flushed = flush()
    if flushed:
        yield flushed
    return current_section


def iter_md_paragraphs(md_path: Path) -> Iterator[tuple[str, str, str]]:
    lines = md_path.read_text(encoding="utf-8-sig").splitlines()
    start_idx = 0

    # Skip YAML frontmatter at top of file.
    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() in ("---", "..."):
                start_idx = idx + 1
                break

    current_section = ""
    fence_char: str | None = None
    fence_len = 0
    in_math_block = False
    buf_lines: list[str] = []
    buf_start_line: int | None = None

    def flush() -> tuple[str, str, str] | None:
        nonlocal buf_lines, buf_start_line
        if not buf_lines or buf_start_line is None:
            buf_lines = []
            buf_start_line = None
            return None
        text = join_lines(buf_lines).strip()
        loc = f"L{buf_start_line:03d}"
        buf_lines = []
        buf_start_line = None
        if not text:
            return None
        return loc, current_section, text

    for idx in range(start_idx, len(lines)):
        line_no = idx + 1
        line = lines[idx]

        if fence_char is not None:
            if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", line):
                fence_char = None
                fence_len = 0
            continue

        if in_math_block:
            if find_unescaped(line, "$$") != -1:
                in_math_block = False
            continue

        fence_match = MD_FENCE_OPEN_RE.match(line)
        if fence_match:
            token = fence_match.group(1)
            info = line[fence_match.end() :]
            if token[0] == "~" or "`" not in info:
                flushed = flush()
                if flushed:
                    yield flushed
                fence_char = token[0]
                fence_len = len(token)
                continue

        stripped = line.strip()

        if stripped.startswith("$$"):
            flushed = flush()
            if flushed:
                yield flushed
            rest = stripped[2:]
            if find_unescaped(rest, "$$") == -1:
                in_math_block = True
            continue

        if not stripped:
            flushed = flush()
            if flushed:
                yield flushed
            continue

        heading_match = MD_HEADING_RE.match(line)
        if heading_match:
            flushed = flush()
            if flushed:
                yield flushed
            current_section = f"{heading_match.group(1)} {heading_match.group(2).strip()}"
            continue

        unquoted = MD_BLOCKQUOTE_RE.sub("", line)
        is_table_separator = "|" in unquoted and MD_TABLE_SEPARATOR_RE.fullmatch(unquoted)
        if MD_HR_RE.match(unquoted) or is_table_separator:
            flushed = flush()
            if flushed:
                yield flushed
            continue

        if not unquoted.strip():
            flushed = flush()
            if flushed:
                yield flushed
            continue

        if MD_LIST_ITEM_RE.match(unquoted):
            flushed = flush()
            if flushed:
                yield flushed

        if buf_start_line is None:
            buf_start_line = line_no
        buf_lines.append(unquoted.strip())

    flushed = flush()
    if flushed:
        yield flushed


def iter_units(input_path: Path) -> Iterator[tuple[str, str, str]]:
    suffix = input_path.suffix.lower()
    if suffix == ".docx":
        return iter_docx_paragraphs(input_path)
    if suffix == ".tex":
        return iter_tex_paragraphs(input_path)
    if suffix == ".md":
        return iter_md_paragraphs(input_path)
    raise ValueError(f"Unsupported format: {suffix}")


def ignored_symbol_spans(text: str, suffix: str) -> list[tuple[int, int]]:
    """Return inline math / inline code spans where formula symbols should not be flagged."""
    spans: list[tuple[int, int]] = []
    if suffix == ".md":
        for match in re.finditer(r"(`+)(.+?)\1", text):
            spans.append((match.start(), match.end()))
        for match in re.finditer(r"(?<!\\)\$(?!\s)([^$\n]+?)(?<!\s)(?<!\\)\$", text):
            spans.append((match.start(), match.end()))
    elif suffix == ".tex":
        for match in re.finditer(r"(?<!\\)\\\(.+?(?<!\\)\\\)", text):
            spans.append((match.start(), match.end()))
        for match in re.finditer(r"(?<!\\)\$(?!\$)([^$\n]+?)(?<!\\)\$", text):
            spans.append((match.start(), match.end()))
    return spans


def inside_spans(start: int, end: int, spans: list[tuple[int, int]]) -> bool:
    return any(s <= start and end <= e for s, e in spans)


def snippet(text: str, start: int, end: int, width: int = 280) -> str:
    left = max(0, start - width // 2)
    right = min(len(text), end + width // 2)
    prefix = "…" if left else ""
    suffix = "…" if right < len(text) else ""
    return prefix + " ".join(text[left:right].split()) + suffix


def scan_file(input_path: Path) -> list[dict[str, str]]:
    suffix = input_path.suffix.lower()
    rows: list[dict[str, str]] = []
    for location_id, section, text in iter_units(input_path):
        search_text = _mask_tex_commands(text) if suffix == ".tex" else text
        skip_spans = ignored_symbol_spans(search_text, suffix)
        ref_flag = reference_like(text)
        unit_matches: list[tuple[int, int, str, str]] = []
        for pattern_code, patterns in CUE_PATTERNS.items():
            seen_spans: set[tuple[int, int]] = set()
            for pattern in patterns:
                for match in pattern.finditer(search_text):
                    span = (match.start(), match.end())
                    if span in seen_spans:
                        continue
                    cue = text[span[0] : span[1]]
                    if cue == "---" and suffix == ".docx":
                        continue
                    if cue in NON_FORMULA_SYMBOLS and inside_spans(span[0], span[1], skip_spans):
                        continue
                    seen_spans.add(span)
                    unit_matches.append((span[0], span[1], pattern_code, cue))

        unit_matches.sort(key=lambda item: (item[0], item[1], item[2]))
        for start, end, pattern_code, cue in unit_matches:
            rows.append(
                {
                    "issue_id": f"C{len(rows) + 1:03d}",
                    "location_id": location_id,
                    "section": section,
                    "reference_like": ref_flag,
                    "pattern_code": pattern_code,
                    "cue_or_trigger": cue,
                    "candidate_text": snippet(text, start, end),
                    "provisional_disposition": "REVIEW_REQUIRED",
                    "integrity_note": "Cue only; verify evidence status, scope, terminology, and claim ceiling in context.",
                    "reviewer_decision": "",
                }
            )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Export defensive-writing, AI-rhetoric, and terminology-drift cue candidates "
            "from a .tex, .md, or .docx manuscript; no candidate is an edit decision."
        )
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Input manuscript path (.tex, .md, or .docx).",
    )
    parser.add_argument("--out", required=True, type=Path, help="Destination CSV path.")
    args = parser.parse_args()

    if not args.input_path.is_file() or args.input_path.suffix.lower() not in SUPPORTED_SUFFIXES:
        parser.error("input_path must name an existing .tex, .md, or .docx file")

    args.out.parent.mkdir(parents=True, exist_ok=True)

    fields = [
        "issue_id",
        "location_id",
        "section",
        "reference_like",
        "pattern_code",
        "cue_or_trigger",
        "candidate_text",
        "provisional_disposition",
        "integrity_note",
        "reviewer_decision",
    ]
    rows = scan_file(args.input_path)

    with args.out.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    counts = Counter(row["pattern_code"] for row in rows)
    print(f"Wrote {len(rows)} cue candidates from {args.input_path.name} to {args.out}")
    if counts:
        summary = ", ".join(f"{code}={counts[code]}" for code in CUE_PATTERNS if counts[code])
        print(f"Pattern breakdown: {summary}")
    print("No editorial decision was made. Review every candidate in context.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

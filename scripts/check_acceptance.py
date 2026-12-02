#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_acceptance.py · MK_Base M4 验收指标实算脚本

从 `analysis/`、`algebra/`、`_cross/` 下全部条目的 YAML frontmatter 与正文
标题实算 M4 验收指标（stable 计数、定理-例题配套率、板块覆盖率、编码等），
按 task-1 / `_meta/m4-plan.md` 的阈值判定，并输出中文指标表。

设计原则：
  * 所有数字都从文件实算，禁止手填（见 `_meta/m4-plan.md` §5 风险对策）；
  * 每个指标独立成函数，最后汇总，便于单独维护；
  * 单个文件 YAML 解析失败不抛异常，计入 `frontmatter` 异常并继续扫描。

口径说明（重要）：
  * 定理-例题配套率：分母为全库**定理条目**（当前 90 条，含尚未 stable 的
    代数定理，因为 M4 DoD 要求「全库 90 条定理」全覆盖）；分子按两种口径给出：
      - 主口径 `stable_theorem_example_coverage`：只统计 `status: stable` 的
        例题（对应 m4-plan §4.1「至少 1 条 stable 例题」与 task-1 字面要求）；
      - 参考口径 `any_example_coverage`：统计任意状态例题（m4-plan 表 1 中
        「32 / 90」基线即按此口径计算），用于观察中间态进度。
    全部条目升为 stable 后两种口径必然一致。
  * 「每章」指 analysis / algebra 下的 01–05 主章节目录；`06-interesting-problems`
    为趣味专题，不要求习题数，故不参与「每章习题」与「每章 applications」判定。
  * 「常见错误」板块匹配 H2/H3 含「常见错误」「常见误区」「易错」的标题。
  * 「直觉理解」板块匹配 H2/H3 含「直觉」「直观」的标题。

用法：
  python scripts/check_acceptance.py                 # 只打印指标与判定
  python scripts/check_acceptance.py --report        # 另写 _meta/acceptance.json
  python scripts/check_acceptance.py --strict-stable # 额外要求全库条目均为 stable

退出码：0 = 验收通过；1 = 存在未达标指标（或扫描失败）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

# ── Windows 控制台强制 UTF-8（GBK 终端下输出中文/符号不报错） ────────────────
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:  # pragma: no cover - 极端环境（如被重定向）忽略
            pass

try:
    import yaml
except ImportError:  # pragma: no cover
    print("❌ 缺少 PyYAML 依赖，请先运行：pip install pyyaml")
    raise SystemExit(1)


# ── 常量 ─────────────────────────────────────────────────────────────────────

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIRS = ("analysis", "algebra", "_cross")

SUBJECT_ORDER = ("analysis", "algebra", "cross")
SUBJECT_LABEL = {"analysis": "数学分析", "algebra": "高等代数", "cross": "跨课"}
TYPE_LABEL = {"definition": "定义", "theorem": "定理", "example": "例题", "problem": "习题"}
STATUS_ORDER = ("stable", "review", "draft")

VALID_TYPES = set(TYPE_LABEL)
VALID_SUBJECTS = set(SUBJECT_ORDER)
VALID_STATUSES = set(STATUS_ORDER)

# M4 阈值（task-1 / _meta/m4-plan.md §4）
THRESHOLDS = {
    "stable_total": 300,
    "stable_analysis": 120,
    "stable_algebra": 120,
    "stable_cross": 10,
    "example_coverage": 0.80,
    "problems_per_chapter": 5,
    "intuition_coverage": 1.0,
    "common_errors_diff_ge3": 1.0,
    "proof_coverage": 1.0,
    "source_section": 1.0,
    "applications_section_missing": 0,
    "latex_violations": 0,
    "id_violations": 0,
    "encoding_violations": 0,
    "frontmatter_errors": 0,
}

# DoD 中列出、但 task-1 阈值清单未单列的检查 → 作为警告级（不影响退出码）
WARN_THRESHOLDS = {
    "cross_themes": 3,               # m4-plan §4.1：跨课主题 ≥ 3
    "common_errors_all": 0.80,       # m4-plan §4.2：全部定理「常见错误」≥ 80%
    "applications_per_chapter": 5,   # m4-plan §4.1：每章含 applications ≥ 5
}

# 板块标题关键词
INTUITION_KEYWORDS = ("直觉", "直观")
COMMON_ERROR_KEYWORDS = ("常见错误", "常见误区", "易错")
PROOF_KEYWORDS = ("证明",)
APPLICATION_KEYWORDS = ("应用",)

# ── 正则 ─────────────────────────────────────────────────────────────────────

FRONTMATTER_RE = re.compile(
    r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL
)
HEADING_RE = re.compile(r"^(#{2,3})\s+(.*?)\s*$")
FENCE_RE = re.compile(r"^\s*(```+|~~~+)")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+?)(?:\|[^\]]*)?\]\]")
MAIN_CHAPTER_RE = re.compile(r"^0[1-5]-")

# ID 规范：数学分析/高等代数 = <SUBJ>-<TYPE>-<3 位数字>；跨课 = CROSS-<3 位数字>
SUBJECT_ID_RE = re.compile(r"^(ANL|ALG)-(AX|DEF|THM|EX|PROB)-(\d{3})$")
CROSS_ID_RE = re.compile(r"^CROSS-(\d{3})$")
SUBJECT_PREFIX = {"analysis": "ANL", "algebra": "ALG", "cross": "CROSS"}
TYPE_SUFFIXES = {
    "definition": {"AX", "DEF"},
    "theorem": {"THM"},
    "example": {"EX"},
    "problem": {"PROB"},
}


# ── 数据结构 ─────────────────────────────────────────────────────────────────


@dataclass
class Entry:
    """一条内容条目的实算数据。"""

    path: Path
    rel_path: str
    fm: dict[str, Any]
    body: str
    headings: list[str]

    @property
    def entry_id(self) -> str:
        value = self.fm.get("id")
        return "" if value is None else str(value).strip()

    @property
    def entry_type(self) -> str:
        value = self.fm.get("type")
        return "" if value is None else str(value).strip()

    @property
    def subject(self) -> str:
        value = self.fm.get("subject")
        return "" if value is None else str(value).strip()

    @property
    def status(self) -> str:
        value = self.fm.get("status")
        return "" if value is None else str(value).strip()

    @property
    def chapter(self) -> str:
        value = self.fm.get("chapter")
        return "" if value is None else str(value).strip()

    @property
    def title(self) -> str:
        value = self.fm.get("title")
        return "" if value is None else str(value)

    @property
    def difficulty(self) -> int | None:
        value = self.fm.get("difficulty")
        if isinstance(value, bool):
            return None
        if isinstance(value, int):
            return value
        try:
            return int(str(value).strip())
        except (TypeError, ValueError):
            return None

    def has_heading_with(self, keywords: tuple[str, ...]) -> bool:
        return any(any(kw in heading for kw in keywords) for heading in self.headings)

    def applications(self) -> list[str]:
        return string_list(self.fm.get("applications"))

    def illustrates(self) -> list[str]:
        return string_list(self.fm.get("illustrates"))


@dataclass
class ScanResult:
    entries: list[Entry]
    frontmatter_errors: list[dict[str, str]]
    encoding_violations: list[dict[str, Any]]
    files_scanned: int


# ── 通用工具 ─────────────────────────────────────────────────────────────────


def string_list(value: Any) -> list[str]:
    """把 YAML 字段归一化为去空白的字符串列表。"""
    if value is None:
        return []
    if isinstance(value, str):
        items = [value]
    elif isinstance(value, (list, tuple, set)):
        items = list(value)
    else:
        items = [value]
    result: list[str] = []
    for item in items:
        if item is None:
            continue
        text = str(item).strip()
        if text:
            result.append(text)
    return result


def has_unrendered_latex(text: str) -> bool:
    """标题/小标题是否含未渲染 LaTeX（与 check_frontmatter.py 的判定保持一致）。"""
    if "$" in text or "\\" in text:
        return True
    return bool(re.search(r"[A-Za-z0-9)\]]\s*\^", text))


def display_width(text: str) -> int:
    """粗略计算终端显示宽度（中日韩全角字符按 2 计）。"""
    width = 0
    for char in text:
        width += 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1
    return width


def pad(text: str, width: int, align: str = "left") -> str:
    padding = max(0, width - display_width(text))
    if align == "right":
        return " " * padding + text
    return text + " " * padding


def ratio_text(covered: int, total: int) -> tuple[str, float]:
    ratio = (covered / total) if total else 0.0
    return f"{covered}/{total} = {ratio * 100:.1f}%", ratio


def id_list_text(ids: list[str], limit: int = 24) -> str:
    if not ids:
        return "无"
    shown = ids[:limit]
    suffix = f" 等 {len(ids)} 条" if len(ids) > limit else ""
    return "、".join(shown) + suffix


def wrap_items(items: list[str], width: int = 88, sep: str = "  ") -> list[str]:
    lines: list[str] = []
    current = ""
    for item in items:
        chunk = (sep if current else "") + item
        if current and display_width(current) + display_width(chunk) > width:
            lines.append(current)
            current = item
        else:
            current += chunk
    if current:
        lines.append(current)
    return lines


# ── 扫描与解析 ───────────────────────────────────────────────────────────────


def read_text_file(path: Path) -> tuple[str, list[str]]:
    """读取文件文本，同时返回 UTF-8/LF 编码问题列表（不抛异常）。"""
    raw = path.read_bytes()
    issues: list[str] = []
    if raw.startswith(b"\xef\xbb\xbf"):
        issues.append("含 UTF-8 BOM")
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        issues.append("疑似 UTF-16 编码")
    if b"\r\n" in raw:
        issues.append("含 CRLF 换行（要求 LF）")
    elif b"\r" in raw:
        issues.append("含 CR 换行（要求 LF）")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        issues.append(f"非 UTF-8 编码（{exc.reason}，偏移 {exc.start}）")
        text = raw.decode("utf-8", errors="replace")

    if text.startswith("\ufeff"):
        text = text[1:]
    return text, issues


def split_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    """拆分 frontmatter 与正文；失败时返回 (None, 正文, 错误说明)。"""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, text, "缺少 YAML frontmatter（文件应以 `---` 开头）"
    raw = match.group(1)
    body = text[match.end():]
    try:
        parsed = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        message = str(exc).splitlines()[0] if str(exc) else "YAML 语法错误"
        return None, body, f"YAML frontmatter 解析失败：{message}"
    if parsed is None:
        return None, body, "frontmatter 为空"
    if not isinstance(parsed, dict):
        return None, body, "frontmatter 不是 key: value 映射结构"
    return parsed, body, None


def extract_headings(body: str) -> list[str]:
    """提取正文中的 H2/H3 小标题（忽略代码围栏内的内容）。"""
    headings: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            headings.append(match.group(2))
    return headings


def validate_core_fields(fm: dict[str, Any]) -> list[str]:
    """校验脚本依赖的核心字段；返回错误说明列表。"""
    errors: list[str] = []
    for field in ("id", "type", "subject", "status"):
        value = fm.get(field)
        if value is None or str(value).strip() == "":
            errors.append(f"缺少核心字段 {field}")
    entry_type = str(fm.get("type") or "").strip()
    if entry_type and entry_type not in VALID_TYPES:
        errors.append(f"type 非法：{entry_type!r}")
    subject = str(fm.get("subject") or "").strip()
    if subject and subject not in VALID_SUBJECTS:
        errors.append(f"subject 非法：{subject!r}")
    status = str(fm.get("status") or "").strip()
    if status and status not in VALID_STATUSES:
        errors.append(f"status 非法：{status!r}")
    return errors


def scan_content(root: Path) -> ScanResult:
    """扫描全部内容文件，收集条目、frontmatter 异常与编码违规。"""
    entries: list[Entry] = []
    frontmatter_errors: list[dict[str, str]] = []
    encoding_violations: list[dict[str, Any]] = []
    files_scanned = 0

    for dirname in CONTENT_DIRS:
        base = root / dirname
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            files_scanned += 1
            rel_path = path.relative_to(root).as_posix()
            text, encoding_issues = read_text_file(path)
            if encoding_issues:
                encoding_violations.append({"file": rel_path, "issues": encoding_issues})

            fm, body, error = split_frontmatter(text)
            if fm is None:
                frontmatter_errors.append(
                    {"file": rel_path, "error": error or "frontmatter 解析失败"}
                )
                continue

            field_errors = validate_core_fields(fm)
            if field_errors:
                entry_id = str(fm.get("id") or "")
                frontmatter_errors.append(
                    {
                        "file": rel_path,
                        "id": entry_id,
                        "error": "；".join(field_errors),
                    }
                )

            entries.append(
                Entry(
                    path=path,
                    rel_path=rel_path,
                    fm=fm,
                    body=body,
                    headings=extract_headings(body),
                )
            )

    entries.sort(key=lambda entry: entry.rel_path)
    return ScanResult(
        entries=entries,
        frontmatter_errors=frontmatter_errors,
        encoding_violations=encoding_violations,
        files_scanned=files_scanned,
    )


def discover_main_chapters(root: Path) -> dict[str, list[str]]:
    """发现 analysis / algebra 的 01–05 主章节目录（06 趣味专题不参与判定）。"""
    chapters: dict[str, list[str]] = {}
    for subject in ("analysis", "algebra"):
        base = root / subject
        names: list[str] = []
        if base.is_dir():
            for child in sorted(base.iterdir()):
                if child.is_dir() and MAIN_CHAPTER_RE.match(child.name):
                    names.append(child.name)
        chapters[subject] = names
    return chapters


# ── 各指标实算（每个指标独立函数） ───────────────────────────────────────────


def metric_status_counts(entries: list[Entry]) -> dict[str, Any]:
    """stable 计数：全库、分学科、状态分布。"""
    counts = Counter(entry.status for entry in entries)
    stable_entries = [entry for entry in entries if entry.status == "stable"]
    non_stable = [entry for entry in entries if entry.status != "stable"]
    stable_by_subject = {
        subject: sum(1 for entry in stable_entries if entry.subject == subject)
        for subject in SUBJECT_ORDER
    }
    unknown_status = sorted(
        status for status in counts if status not in VALID_STATUSES
    )
    return {
        "total_entries": len(entries),
        "counts": {
            "stable": counts.get("stable", 0),
            "review": counts.get("review", 0),
            "draft": counts.get("draft", 0),
            "other": sum(counts.get(s, 0) for s in unknown_status),
        },
        "unknown_status_values": unknown_status,
        "stable_total": len(stable_entries),
        "stable_by_subject": stable_by_subject,
        "non_stable_total": len(non_stable),
        "non_stable_by_status": {
            status: sum(1 for entry in non_stable if entry.status == status)
            for status in ("review", "draft")
        },
        "non_stable_sample": [entry.entry_id for entry in non_stable][:30],
        "stable_ids": sorted(entry.entry_id for entry in stable_entries if entry.entry_id),
    }


def metric_cross_themes(entries: list[Entry]) -> dict[str, Any]:
    """跨课主题数：stable cross 条目 tags 去重，排除「跨课」。"""
    themes: set[str] = set()
    for entry in entries:
        if entry.subject != "cross" or entry.status != "stable":
            continue
        for tag in string_list(entry.fm.get("tags")):
            if tag != "跨课":
                themes.add(tag)
    return {"count": len(themes), "themes": sorted(themes)}


def metric_applications_stable(
    entries: list[Entry], main_chapters: dict[str, list[str]]
) -> dict[str, Any]:
    """每门课 / 每章含非空 applications 的 stable 条目数。"""
    stable_with_apps = [
        entry
        for entry in entries
        if entry.status == "stable" and entry.applications()
    ]
    by_subject = {
        subject: sum(1 for entry in stable_with_apps if entry.subject == subject)
        for subject in SUBJECT_ORDER
    }
    by_chapter: dict[str, int] = {}
    for entry in stable_with_apps:
        key = f"{entry.subject}/{entry.chapter}"
        by_chapter[key] = by_chapter.get(key, 0) + 1

    # DoD「每章 ≥ 5」所需的主章节行（缺失章节按 0 计）
    chapter_rows: list[dict[str, Any]] = []
    for subject in ("analysis", "algebra"):
        for chapter in main_chapters.get(subject, []):
            chapter_rows.append(
                {
                    "subject": subject,
                    "chapter": chapter,
                    "count": by_chapter.get(f"{subject}/{chapter}", 0),
                    "threshold": WARN_THRESHOLDS["applications_per_chapter"],
                }
            )

    return {
        "stable_with_applications_total": len(stable_with_apps),
        "by_subject": by_subject,
        "by_chapter": dict(sorted(by_chapter.items())),
        "main_chapter_rows": chapter_rows,
    }


def metric_theorem_example_coverage(entries: list[Entry]) -> dict[str, Any]:
    """定理-例题配套率：被例题 illustrates 覆盖的定理 / 全库定理条目。"""
    theorems = [entry for entry in entries if entry.entry_type == "theorem"]
    theorem_ids = {entry.entry_id for entry in theorems if entry.entry_id}
    all_ids = {entry.entry_id for entry in entries if entry.entry_id}

    def covered_by(examples: list[Entry]) -> tuple[set[str], list[dict[str, str]]]:
        covered: set[str] = set()
        dangling: list[dict[str, str]] = []
        for example in examples:
            for target in example.illustrates():
                if target in theorem_ids:
                    covered.add(target)
                elif target not in all_ids:
                    dangling.append({"example": example.entry_id, "missing_id": target})
        return covered, dangling

    stable_examples = [
        entry
        for entry in entries
        if entry.entry_type == "example" and entry.status == "stable"
    ]
    all_examples = [entry for entry in entries if entry.entry_type == "example"]

    stable_covered, stable_dangling = covered_by(stable_examples)
    any_covered, any_dangling = covered_by(all_examples)

    by_subject: dict[str, dict[str, Any]] = {}
    for subject in SUBJECT_ORDER:
        subject_theorems = [entry for entry in theorems if entry.subject == subject]
        subject_ids = {entry.entry_id for entry in subject_theorems if entry.entry_id}
        by_subject[subject] = {
            "covered_by_stable_examples": len(subject_ids & stable_covered),
            "covered_by_any_example": len(subject_ids & any_covered),
            "total": len(subject_ids),
        }

    def summarize(covered: set[str]) -> dict[str, Any]:
        total = len(theorem_ids)
        ratio = (len(covered) / total) if total else 0.0
        return {
            "covered": len(covered),
            "total": total,
            "ratio": round(ratio, 4),
            "uncovered_theorems": sorted(theorem_ids - covered),
        }

    stable_summary = summarize(stable_covered)
    any_summary = summarize(any_covered)

    return {
        **stable_summary,
        "by_subject": by_subject,
        "stable_example_count": len(stable_examples),
        "any_example_coverage": {
            **any_summary,
            "example_count": len(all_examples),
        },
        "dangling_illustrates": stable_dangling + any_dangling,
    }


def metric_problems(
    entries: list[Entry], main_chapters: dict[str, list[str]]
) -> dict[str, Any]:
    """每章 stable problem 中 difficulty 3–4 的数量。"""
    stable_problems = [
        entry
        for entry in entries
        if entry.entry_type == "problem" and entry.status == "stable"
    ]
    rows: list[dict[str, Any]] = []
    for subject in ("analysis", "algebra"):
        for chapter in main_chapters.get(subject, []):
            chapter_problems = [
                entry
                for entry in stable_problems
                if entry.subject == subject and entry.chapter == chapter
            ]
            count_3_4 = sum(
                1 for entry in chapter_problems if entry.difficulty in (3, 4)
            )
            rows.append(
                {
                    "subject": subject,
                    "chapter": chapter,
                    "count_3_4": count_3_4,
                    "stable_problems": len(chapter_problems),
                    "threshold": THRESHOLDS["problems_per_chapter"],
                    "ok": count_3_4 >= THRESHOLDS["problems_per_chapter"],
                }
            )
    passing = sum(1 for row in rows if row["ok"])
    return {
        "chapters_total": len(rows),
        "chapters_passing": passing,
        "all_ok": passing == len(rows),
        "rows": rows,
    }


def metric_intuition_coverage(entries: list[Entry]) -> dict[str, Any]:
    """定义 + 定理的「直觉理解」板块覆盖率。"""
    targets = [entry for entry in entries if entry.entry_type in ("definition", "theorem")]
    missing = [
        entry.entry_id
        for entry in targets
        if not entry.has_heading_with(INTUITION_KEYWORDS)
    ]
    covered = len(targets) - len(missing)
    text, ratio = ratio_text(covered, len(targets))
    return {
        "covered": covered,
        "total": len(targets),
        "ratio": round(ratio, 4),
        "text": text,
        "missing": missing,
    }


def metric_common_errors(entries: list[Entry]) -> dict[str, Any]:
    """定理「常见错误」板块覆盖率（difficulty≥3 与全部两个口径）。"""
    theorems = [entry for entry in entries if entry.entry_type == "theorem"]

    def build(subset: list[Entry]) -> dict[str, Any]:
        missing = [
            entry.entry_id
            for entry in subset
            if not entry.has_heading_with(COMMON_ERROR_KEYWORDS)
        ]
        covered = len(subset) - len(missing)
        text, ratio = ratio_text(covered, len(subset))
        return {
            "covered": covered,
            "total": len(subset),
            "ratio": round(ratio, 4),
            "text": text,
            "missing": missing,
        }

    hard = [entry for entry in theorems if (entry.difficulty or 0) >= 3]
    return {
        "difficulty_ge3": build(hard),
        "all": build(theorems),
    }


def metric_proof_coverage(entries: list[Entry]) -> dict[str, Any]:
    """定理「证明」板块覆盖率。"""
    theorems = [entry for entry in entries if entry.entry_type == "theorem"]
    missing = [
        entry.entry_id
        for entry in theorems
        if not entry.has_heading_with(PROOF_KEYWORDS)
    ]
    covered = len(theorems) - len(missing)
    text, ratio = ratio_text(covered, len(theorems))
    return {
        "covered": covered,
        "total": len(theorems),
        "ratio": round(ratio, 4),
        "text": text,
        "missing": missing,
    }


def metric_source_section(entries: list[Entry]) -> dict[str, Any]:
    """source 字段含「§」的条目比例。"""
    missing = [
        entry.entry_id
        for entry in entries
        if "§" not in str(entry.fm.get("source") or "")
    ]
    covered = len(entries) - len(missing)
    text, ratio = ratio_text(covered, len(entries))
    return {
        "covered": covered,
        "total": len(entries),
        "ratio": round(ratio, 4),
        "text": text,
        "missing": missing,
    }


def metric_applications_section(entries: list[Entry]) -> dict[str, Any]:
    """applications 非空但正文没有「应用」板块的条目。"""
    missing = [
        entry
        for entry in entries
        if entry.applications() and not entry.has_heading_with(APPLICATION_KEYWORDS)
    ]
    by_status = Counter(entry.status for entry in missing)
    return {
        "count": len(missing),
        "by_status": {status: by_status.get(status, 0) for status in STATUS_ORDER},
        "entries": [
            {
                "id": entry.entry_id,
                "status": entry.status,
                "subject": entry.subject,
                "type": entry.entry_type,
            }
            for entry in missing
        ],
    }


def metric_latex_violations(entries: list[Entry]) -> dict[str, Any]:
    """title / 正文 H2/H3 小标题含未渲染 LaTeX 的条目数。"""
    violations: list[dict[str, str]] = []
    entry_ids: set[str] = set()
    for entry in entries:
        title = entry.title
        if title and has_unrendered_latex(title):
            violations.append(
                {"id": entry.entry_id, "kind": "title", "text": title}
            )
            entry_ids.add(entry.entry_id)
        for heading in entry.headings:
            if has_unrendered_latex(heading):
                violations.append(
                    {"id": entry.entry_id, "kind": "heading", "text": heading}
                )
                entry_ids.add(entry.entry_id)
    return {
        "entry_count": len(entry_ids),
        "violation_count": len(violations),
        "violations": violations,
    }


def metric_id_consistency(entries: list[Entry]) -> dict[str, Any]:
    """ID 唯一性 + 「前缀 ↔ subject / 后缀 ↔ type / 文件名 ↔ id」一致性。"""
    violations: list[dict[str, Any]] = []
    id_map: dict[str, list[str]] = defaultdict(list)
    for entry in entries:
        if entry.entry_id:
            id_map[entry.entry_id].append(entry.rel_path)
    duplicates = {
        entry_id: sorted(paths)
        for entry_id, paths in id_map.items()
        if len(paths) > 1
    }
    for entry_id, paths in sorted(duplicates.items()):
        violations.append(
            {
                "kind": "duplicate_id",
                "id": entry_id,
                "files": paths,
                "detail": f"ID 重复：{entry_id}",
            }
        )

    for entry in entries:
        entry_id = entry.entry_id
        if not entry_id:
            violations.append(
                {
                    "kind": "missing_id",
                    "id": "",
                    "files": [entry.rel_path],
                    "detail": "缺少 id 字段",
                }
            )
            continue

        subject_match = SUBJECT_ID_RE.match(entry_id)
        cross_match = CROSS_ID_RE.match(entry_id)
        if subject_match:
            prefix, suffix, _number = subject_match.groups()
            expected_prefix = SUBJECT_PREFIX.get(entry.subject)
            if expected_prefix != prefix:
                violations.append(
                    {
                        "kind": "subject_prefix",
                        "id": entry_id,
                        "files": [entry.rel_path],
                        "detail": f"ID 前缀 {prefix} 与 subject={entry.subject!r} 不一致",
                    }
                )
            allowed_suffixes = TYPE_SUFFIXES.get(entry.entry_type, set())
            if suffix not in allowed_suffixes:
                violations.append(
                    {
                        "kind": "type_suffix",
                        "id": entry_id,
                        "files": [entry.rel_path],
                        "detail": (
                            f"ID 后缀 {suffix} 与 type={entry.entry_type!r} 不一致"
                            f"（应为 {'/'.join(sorted(allowed_suffixes)) or '未知'}）"
                        ),
                    }
                )
        elif cross_match:
            if entry.subject != "cross":
                violations.append(
                    {
                        "kind": "subject_prefix",
                        "id": entry_id,
                        "files": [entry.rel_path],
                        "detail": f"CROSS ID 的 subject 应为 cross，实为 {entry.subject!r}",
                    }
                )
        else:
            violations.append(
                {
                    "kind": "id_format",
                    "id": entry_id,
                    "files": [entry.rel_path],
                    "detail": f"ID 不符合命名规范：{entry_id!r}",
                }
            )

        if entry.path.stem != entry_id:
            violations.append(
                {
                    "kind": "filename",
                    "id": entry_id,
                    "files": [entry.rel_path],
                    "detail": f"文件名 {entry.path.stem!r} 与 id {entry_id!r} 不一致",
                }
            )

    return {
        "violation_count": len(violations),
        "duplicates": duplicates,
        "violations": violations,
    }


def metric_index_coverage(root: Path, entries: list[Entry]) -> dict[str, Any]:
    """`_meta/index.md` 是否收录全部 stable ID（警告级）。"""
    index_path = root / "_meta" / "index.md"
    stable_ids = {
        entry.entry_id
        for entry in entries
        if entry.status == "stable" and entry.entry_id
    }
    if not index_path.is_file():
        return {
            "exists": False,
            "stable_id_count": len(stable_ids),
            "missing_ids": sorted(stable_ids),
            "extra_ids": [],
        }
    text = index_path.read_text(encoding="utf-8", errors="replace")
    linked_ids = {match.group(1).strip() for match in WIKILINK_RE.finditer(text)}
    missing_ids = sorted(stable_ids - linked_ids)
    extra_ids = sorted(linked_ids - stable_ids)
    return {
        "exists": True,
        "stable_id_count": len(stable_ids),
        "missing_ids": missing_ids,
        "extra_ids": extra_ids,
    }


# ── 汇总 ─────────────────────────────────────────────────────────────────────


def collect_metrics(
    root: Path, scan: ScanResult, main_chapters: dict[str, list[str]]
) -> dict[str, Any]:
    entries = scan.entries
    return {
        "status": metric_status_counts(entries),
        "cross_themes": metric_cross_themes(entries),
        "applications_stable": metric_applications_stable(entries, main_chapters),
        "theorem_example_coverage": metric_theorem_example_coverage(entries),
        "problems": metric_problems(entries, main_chapters),
        "intuition": metric_intuition_coverage(entries),
        "common_errors": metric_common_errors(entries),
        "proof": metric_proof_coverage(entries),
        "source_section": metric_source_section(entries),
        "applications_section": metric_applications_section(entries),
        "latex": metric_latex_violations(entries),
        "ids": metric_id_consistency(entries),
        "encoding": {
            "count": len(scan.encoding_violations),
            "files": scan.encoding_violations,
        },
        "index": metric_index_coverage(root, entries),
        "frontmatter": {
            "count": len(scan.frontmatter_errors),
            "errors": scan.frontmatter_errors,
        },
        "files_scanned": scan.files_scanned,
        "entries_parsed": len(entries),
    }


def evaluate(metrics: dict[str, Any], strict_stable: bool) -> tuple[list[dict], list[dict]]:
    """按阈值判定，返回 (failures, warnings)。"""
    failures: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    def fail(key: str, label: str, actual: Any, required: str, detail: str = "") -> None:
        failures.append(
            {
                "key": key,
                "label": label,
                "actual": actual,
                "required": required,
                "detail": detail,
            }
        )

    def warn(key: str, label: str, actual: Any, required: str, detail: str = "") -> None:
        warnings.append(
            {
                "key": key,
                "label": label,
                "actual": actual,
                "required": required,
                "detail": detail,
            }
        )

    status = metrics["status"]
    stable_total = status["stable_total"]
    stable_by_subject = status["stable_by_subject"]

    if stable_total < THRESHOLDS["stable_total"]:
        fail(
            "stable_total",
            "全库 stable 条目",
            stable_total,
            f"≥ {THRESHOLDS['stable_total']}",
            f"缺口 {THRESHOLDS['stable_total'] - stable_total} 条",
        )
    for subject, minimum in (
        ("analysis", THRESHOLDS["stable_analysis"]),
        ("algebra", THRESHOLDS["stable_algebra"]),
        ("cross", THRESHOLDS["stable_cross"]),
    ):
        actual = stable_by_subject.get(subject, 0)
        if actual < minimum:
            fail(
                f"stable_{subject}",
                f"{SUBJECT_LABEL[subject]} stable 条目",
                actual,
                f"≥ {minimum}",
                f"缺口 {minimum - actual} 条",
            )

    # 定理-例题配套率（stable 例题主口径）
    coverage = metrics["theorem_example_coverage"]
    any_coverage = coverage["any_example_coverage"]
    if (coverage["ratio"] or 0.0) < THRESHOLDS["example_coverage"]:
        gap = max(0, int(-(-THRESHOLDS["example_coverage"] * coverage["total"] // 1)) - coverage["covered"])
        fail(
            "example_coverage",
            "定理-例题配套率（stable 例题 / 全库定理）",
            f"{coverage['covered']}/{coverage['total']} = {coverage['ratio'] * 100:.1f}%",
            f"≥ {THRESHOLDS['example_coverage'] * 100:.0f}%",
            (
                f"未覆盖定理 {len(coverage['uncovered_theorems'])} 条（至少还差 {gap} 条）；"
                f"参考：任意状态例题口径 {any_coverage['covered']}/{any_coverage['total']}"
                f" = {any_coverage['ratio'] * 100:.1f}%"
            ),
        )

    # 每章 stable 习题（难度 3–4）
    problems = metrics["problems"]
    if not problems["all_ok"]:
        bad_rows = [row for row in problems["rows"] if not row["ok"]]
        fail(
            "problems_per_chapter",
            "每章 stable 习题（难度 3–4）",
            f"{problems['chapters_passing']}/{problems['chapters_total']} 章达标",
            f"每章 ≥ {THRESHOLDS['problems_per_chapter']} 道",
            "未达标：" + "、".join(
                f"{SUBJECT_LABEL[row['subject']]}/{row['chapter']}={row['count_3_4']}"
                for row in bad_rows
            ),
        )

    # 直觉理解
    intuition = metrics["intuition"]
    if intuition["missing"]:
        fail(
            "intuition_coverage",
            "定义+定理「直觉理解」板块覆盖率",
            intuition["text"],
            "= 100%",
            f"缺少板块：{id_list_text(intuition['missing'])}",
        )

    # 常见错误（难度≥3 硬门槛；全部口径为 DoD 警告级）
    common_errors = metrics["common_errors"]
    hard_errors = common_errors["difficulty_ge3"]
    if hard_errors["total"] and hard_errors["missing"]:
        fail(
            "common_errors_diff_ge3",
            "定理「常见错误」覆盖率（难度≥3）",
            hard_errors["text"],
            "= 100%",
            f"缺少板块：{id_list_text(hard_errors['missing'])}",
        )
    all_errors = common_errors["all"]
    if (
        all_errors["total"]
        and all_errors["ratio"] < WARN_THRESHOLDS["common_errors_all"]
    ):
        warn(
            "common_errors_all",
            "定理「常见错误」覆盖率（全部定理，DoD ≥ 80%）",
            all_errors["text"],
            f"≥ {WARN_THRESHOLDS['common_errors_all'] * 100:.0f}%",
            f"缺少板块：{id_list_text(all_errors['missing'])}",
        )

    # 证明
    proof = metrics["proof"]
    if proof["missing"]:
        fail(
            "proof_coverage",
            "定理「证明」板块覆盖率",
            proof["text"],
            "= 100%",
            f"缺少板块：{id_list_text(proof['missing'])}",
        )

    # source 精确到节
    source = metrics["source_section"]
    if source["missing"]:
        fail(
            "source_section",
            "source 含「§」比例",
            source["text"],
            "= 100%",
            f"缺少「§」：{id_list_text(source['missing'])}",
        )

    # applications 非空但缺应用板块
    apps_section = metrics["applications_section"]
    if apps_section["count"] > 0:
        by_status = apps_section["by_status"]
        detail = (
            f"其中 stable {by_status['stable']} 条、review {by_status['review']} 条、"
            f"draft {by_status['draft']} 条；"
            + "示例："
            + id_list_text([item["id"] for item in apps_section["entries"]], limit=20)
        )
        fail(
            "applications_section_missing",
            "applications 非空但缺「应用」板块的条目数",
            apps_section["count"],
            "= 0",
            detail,
        )

    # 标题/小标题未渲染 LaTeX
    latex = metrics["latex"]
    if latex["entry_count"] > 0:
        detail_items = [
            f"{item['id']}:{item['kind']}={item['text']}"
            for item in latex["violations"][:10]
        ]
        fail(
            "latex_violations",
            "标题/小标题含未渲染 LaTeX 的条目数",
            latex["entry_count"],
            "= 0",
            f"示例：{id_list_text(detail_items, limit=10)}",
        )

    # ID 一致性
    ids = metrics["ids"]
    if ids["violation_count"] > 0:
        fail(
            "id_violations",
            "ID 唯一性 / 前缀 / 类型 / 文件名一致性违规",
            ids["violation_count"],
            "= 0",
            f"示例：{id_list_text([item['detail'] for item in ids['violations']], limit=10)}",
        )

    # 编码
    encoding = metrics["encoding"]
    if encoding["count"] > 0:
        detail = "；".join(
            f"{item['file']}（{'，'.join(item['issues'])}）"
            for item in encoding["files"][:10]
        )
        fail(
            "encoding_violations",
            "UTF-8 + LF 编码违规文件",
            encoding["count"],
            "= 0",
            f"违规文件：{detail}",
        )

    # frontmatter 解析/核心字段异常
    frontmatter = metrics["frontmatter"]
    if frontmatter["count"] > 0:
        detail = "；".join(
            f"{item['file']}（{item['error']}）" for item in frontmatter["errors"][:10]
        )
        fail(
            "frontmatter_errors",
            "frontmatter 解析 / 核心字段异常",
            frontmatter["count"],
            "= 0",
            f"异常文件：{detail}",
        )

    # 严格模式：所有条目必须 stable
    if strict_stable and status["non_stable_total"] > 0:
        non_stable = status["non_stable_by_status"]
        fail(
            "strict_stable",
            "严格模式：非 stable 条目数",
            status["non_stable_total"],
            "= 0",
            (
                f"review {non_stable.get('review', 0)} 条、draft {non_stable.get('draft', 0)} 条；"
                f"示例：{id_list_text(status['non_stable_sample'])}"
            ),
        )

    # ── 警告级（DoD 中列出，但不影响退出码） ──
    cross_themes = metrics["cross_themes"]
    if cross_themes["count"] < WARN_THRESHOLDS["cross_themes"]:
        warn(
            "cross_themes",
            "跨课主题数（DoD ≥ 3）",
            cross_themes["count"],
            f"≥ {WARN_THRESHOLDS['cross_themes']}",
        )

    apps_stable = metrics["applications_stable"]
    low_chapters = [
        row
        for row in apps_stable["main_chapter_rows"]
        if row["count"] < WARN_THRESHOLDS["applications_per_chapter"]
    ]
    if low_chapters:
        warn(
            "applications_per_chapter",
            "每章含 applications 的 stable 条目数（DoD 每章 ≥ 5）",
            f"{len(apps_stable['main_chapter_rows']) - len(low_chapters)}/"
            f"{len(apps_stable['main_chapter_rows'])} 章达标",
            f"每章 ≥ {WARN_THRESHOLDS['applications_per_chapter']}",
            "未达标：" + "、".join(
                f"{SUBJECT_LABEL[row['subject']]}/{row['chapter']}={row['count']}"
                for row in low_chapters
            ),
        )

    index = metrics["index"]
    if not index["exists"]:
        warn("index_missing", "_meta/index.md 索引文件", "不存在", "存在（警告级）")
    elif index["missing_ids"]:
        warn(
            "index_incomplete",
            "_meta/index.md 缺失 stable ID（警告级）",
            len(index["missing_ids"]),
            "= 0",
            f"缺失：{id_list_text(index['missing_ids'])}",
        )

    return failures, warnings


# ── 输出 ─────────────────────────────────────────────────────────────────────


def print_table(rows: list[tuple[str, str, str, str]]) -> None:
    """打印中文指标表：指标 | 实测 | 门槛 | 结果。"""
    header = ("指标", "实测", "门槛", "结果")
    all_rows = [header, *rows]
    widths = [
        max(display_width(row[column]) for row in all_rows) for column in range(3)
    ]
    line = "─" * (sum(widths) + 2 * 3 + 6)
    print(line)
    print(
        pad(header[0], widths[0])
        + "  "
        + pad(header[1], widths[1])
        + "  "
        + pad(header[2], widths[2])
        + "  "
        + header[3]
    )
    print(line)
    for name, actual, threshold, icon in rows:
        print(
            pad(name, widths[0])
            + "  "
            + pad(actual, widths[1], "right")
            + "  "
            + pad(threshold, widths[2])
            + "  "
            + icon
        )
    print(line)


def icon_for(ok: bool) -> str:
    return "✅" if ok else "❌"


def print_report(
    root: Path,
    metrics: dict[str, Any],
    failures: list[dict],
    warnings: list[dict],
    strict_stable: bool,
    report_path: Path | None,
) -> None:
    status = metrics["status"]
    coverage = metrics["theorem_example_coverage"]
    any_coverage = coverage["any_example_coverage"]
    problems = metrics["problems"]
    intuition = metrics["intuition"]
    common_errors = metrics["common_errors"]
    proof = metrics["proof"]
    source = metrics["source_section"]
    apps_section = metrics["applications_section"]
    latex = metrics["latex"]
    ids = metrics["ids"]
    encoding = metrics["encoding"]
    frontmatter = metrics["frontmatter"]
    index = metrics["index"]
    cross_themes = metrics["cross_themes"]
    apps_stable = metrics["applications_stable"]

    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    print("")
    print("═" * 92)
    print("MK_Base · M4 验收指标实算（scripts/check_acceptance.py）")
    print(f"仓库根目录：{root}")
    print(f"生成时间：{generated_at}")
    print(f"验收模式：{'严格（--strict-stable，要求全库 stable）' if strict_stable else '常规（M4 中间态）'}")
    print("═" * 92)
    print(
        f"扫描内容文件 {metrics['files_scanned']} 个，成功解析 {metrics['entries_parsed']} 个，"
        f"frontmatter 异常 {frontmatter['count']} 个。"
    )
    counts = status["counts"]
    print(
        f"条目状态：stable {counts['stable']} · review {counts['review']} · "
        f"draft {counts['draft']}"
        + (f" · 其他 {counts['other']}" if counts["other"] else "")
        + f"（共解析 {status['total_entries']} 条）"
    )

    # ── 指标总览 ──
    intuition_ok = not intuition["missing"]
    hard_errors = common_errors["difficulty_ge3"]
    all_errors = common_errors["all"]
    common_hard_ok = not hard_errors["missing"]
    common_all_ok = (
        all_errors["total"] == 0
        or all_errors["ratio"] >= WARN_THRESHOLDS["common_errors_all"]
    )
    proof_ok = not proof["missing"]
    source_ok = not source["missing"]
    cross_themes_ok = cross_themes["count"] >= WARN_THRESHOLDS["cross_themes"]
    index_ok = index["exists"] and not index["missing_ids"]

    print("")
    print("指标总览")
    table_rows: list[tuple[str, str, str, str]] = [
        (
            "全库 stable 条目",
            str(status["stable_total"]),
            f"≥ {THRESHOLDS['stable_total']}",
            icon_for(status["stable_total"] >= THRESHOLDS["stable_total"]),
        ),
        (
            "数学分析 stable",
            str(status["stable_by_subject"]["analysis"]),
            f"≥ {THRESHOLDS['stable_analysis']}",
            icon_for(
                status["stable_by_subject"]["analysis"]
                >= THRESHOLDS["stable_analysis"]
            ),
        ),
        (
            "高等代数 stable",
            str(status["stable_by_subject"]["algebra"]),
            f"≥ {THRESHOLDS['stable_algebra']}",
            icon_for(
                status["stable_by_subject"]["algebra"]
                >= THRESHOLDS["stable_algebra"]
            ),
        ),
        (
            "跨课 stable",
            str(status["stable_by_subject"]["cross"]),
            f"≥ {THRESHOLDS['stable_cross']}",
            icon_for(
                status["stable_by_subject"]["cross"] >= THRESHOLDS["stable_cross"]
            ),
        ),
        (
            "跨课主题数（stable tags 去重，排除「跨课」）",
            str(cross_themes["count"]),
            f"DoD ≥ {WARN_THRESHOLDS['cross_themes']}",
            "✅" if cross_themes_ok else "⚠️",
        ),
        (
            "定理-例题配套率（stable 例题 / 全库定理）",
            coverage["text"] if "text" in coverage else (
                f"{coverage['covered']}/{coverage['total']} = "
                f"{coverage['ratio'] * 100:.1f}%"
            ),
            f"≥ {THRESHOLDS['example_coverage'] * 100:.0f}%",
            icon_for(coverage["ratio"] >= THRESHOLDS["example_coverage"]),
        ),
        (
            "  参考：任意状态例题口径（m4-plan 基线算法）",
            f"{any_coverage['covered']}/{any_coverage['total']} = "
            f"{any_coverage['ratio'] * 100:.1f}%",
            "参考",
            "—",
        ),
        (
            "每章 stable 习题（难度 3–4）",
            f"{problems['chapters_passing']}/{problems['chapters_total']} 章达标",
            f"每章 ≥ {THRESHOLDS['problems_per_chapter']}",
            icon_for(problems["all_ok"]),
        ),
        (
            "定义+定理「直觉理解」板块覆盖率",
            intuition["text"],
            "= 100%",
            icon_for(intuition_ok),
        ),
        (
            "定理「常见错误」覆盖率（难度≥3）",
            hard_errors["text"],
            "= 100%",
            icon_for(common_hard_ok),
        ),
        (
            "定理「常见错误」覆盖率（全部定理）",
            all_errors["text"],
            f"DoD ≥ {WARN_THRESHOLDS['common_errors_all'] * 100:.0f}%",
            "✅" if common_all_ok else "⚠️",
        ),
        (
            "定理「证明」板块覆盖率",
            proof["text"],
            "= 100%",
            icon_for(proof_ok),
        ),
        (
            "source 含「§」比例",
            source["text"],
            "= 100%",
            icon_for(source_ok),
        ),
        (
            "applications 非空但缺「应用」板块的条目数",
            str(apps_section["count"]),
            "= 0",
            icon_for(apps_section["count"] == 0),
        ),
        (
            "标题/小标题含未渲染 LaTeX 的条目数",
            str(latex["entry_count"]),
            "= 0",
            icon_for(latex["entry_count"] == 0),
        ),
        (
            "ID 唯一性 / 前缀 / 类型 / 文件名一致性违规",
            str(ids["violation_count"]),
            "= 0",
            icon_for(ids["violation_count"] == 0),
        ),
        (
            "UTF-8 + LF 编码违规文件",
            str(encoding["count"]),
            "= 0",
            icon_for(encoding["count"] == 0),
        ),
        (
            "frontmatter 解析 / 核心字段异常",
            str(frontmatter["count"]),
            "= 0",
            icon_for(frontmatter["count"] == 0),
        ),
        (
            "_meta/index.md 缺失 stable ID（警告级）",
            str(len(index["missing_ids"])),
            "= 0",
            "✅" if index_ok else "⚠️",
        ),
    ]
    if strict_stable:
        table_rows.append(
            (
                "严格模式：非 stable 条目数",
                str(status["non_stable_total"]),
                "= 0",
                icon_for(status["non_stable_total"] == 0),
            )
        )
    print_table(table_rows)

    # ── 失败项 ──
    print("")
    if failures:
        print(f"失败项（{len(failures)} 项，不达标即 exit 1）")
        for index_no, failure in enumerate(failures, 1):
            print(
                f"  {index_no:>2}. ❌ {failure['label']}：{failure['actual']}"
                f"（要求 {failure['required']}）"
            )
            if failure.get("detail"):
                print(f"      ↳ {failure['detail']}")
    else:
        print("✅ 失败项（0 项）：全部硬性指标达标。")

    # ── 每章 stable 习题明细 ──
    print("")
    print(f"每章 stable 习题（难度 3–4，门槛 ≥ {THRESHOLDS['problems_per_chapter']} 道）")
    for row in problems["rows"]:
        mark = "✅" if row["ok"] else "❌"
        print(
            f"  {SUBJECT_LABEL[row['subject']]}/{row['chapter']:<24}"
            f" 难度3–4 共 {row['count_3_4']:>2} 道（stable 习题共 {row['stable_problems']:>2} 道） {mark}"
        )

    # ── applications 明细 ──
    print("")
    print("每门课 / 每章含非空 applications 字段的 stable 条目数")
    for subject in SUBJECT_ORDER:
        print(f"  {SUBJECT_LABEL[subject]}：{apps_stable['by_subject'][subject]} 条")
    for chapter_key, count in apps_stable["by_chapter"].items():
        print(f"      {chapter_key}：{count} 条")

    # ── 跨课主题 ──
    print("")
    print(f"跨课主题（{cross_themes['count']} 个，stable cross 条目 tags 去重、排除「跨课」）")
    if cross_themes["themes"]:
        for line in wrap_items(cross_themes["themes"], width=86):
            print(f"  {line}")
    else:
        print("  （无）")

    # ── 未覆盖定理 ──
    print("")
    print(
        f"未覆盖定理（stable 例题口径：{len(coverage['uncovered_theorems'])} 条）"
    )
    if coverage["uncovered_theorems"]:
        for line in wrap_items(coverage["uncovered_theorems"], width=86):
            print(f"  {line}")
    else:
        print("  （无，全部定理均被 stable 例题覆盖）")
    print(
        f"参考：任意状态例题口径未覆盖 {len(any_coverage['uncovered_theorems'])} 条；"
        f"覆盖 {any_coverage['covered']}/{any_coverage['total']}"
        f"（m4-plan 表 1 的 32 / 90 基线即此口径，但其分母/算法为当时快照）。"
    )

    # ── 警告 ──
    print("")
    if warnings:
        print(f"警告项（{len(warnings)} 项，DoD 提醒，不影响退出码）")
        for index_no, warning in enumerate(warnings, 1):
            print(
                f"  {index_no:>2}. ⚠️ {warning['label']}：{warning['actual']}"
                f"（要求 {warning['required']}）"
            )
            if warning.get("detail"):
                print(f"      ↳ {warning['detail']}")
    else:
        print("警告项（0 项）：无。")

    # ── 结论 ──
    print("")
    print("═" * 92)
    if failures:
        if strict_stable:
            print(
                f"❌ M4 严格验收未通过：{len(failures)} 项指标未达标"
                f"（警告 {len(warnings)} 项）。"
            )
        else:
            print(
                f"❌ M4 验收未通过：{len(failures)} 项指标未达标"
                f"（警告 {len(warnings)} 项）。当前为 M4 中间态，未达标属预期；"
                f"内容批次完成后请复跑本脚本。"
            )
    else:
        print(f"✅ M4 验收通过：全部指标达标（警告 {len(warnings)} 项）。")
    if report_path is not None:
        print(f"报告已写入：{report_path}")
    print("═" * 92)


def build_json_report(
    root: Path,
    scan: ScanResult,
    metrics: dict[str, Any],
    failures: list[dict],
    warnings: list[dict],
    strict_stable: bool,
) -> dict[str, Any]:
    coverage = metrics["theorem_example_coverage"]
    return {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "generator": "scripts/check_acceptance.py",
        "repo_root": str(root),
        "strict_stable": strict_stable,
        "passed": len(failures) == 0,
        "files_scanned": scan.files_scanned,
        "entries_parsed": len(scan.entries),
        "thresholds": THRESHOLDS,
        "warning_thresholds": WARN_THRESHOLDS,
        "metrics": metrics,
        "failures": failures,
        "warnings": warnings,
        # task-1 要求报告包含「未覆盖定理列表」：主口径（stable 例题）置顶，
        # 同时保留任意状态例题口径，便于跟踪 M4 中间态进度。
        "uncovered_theorems": coverage["uncovered_theorems"],
        "uncovered_theorems_any_example": coverage["any_example_coverage"][
            "uncovered_theorems"
        ],
    }


def write_json_report(path: Path, report: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


# ── 主程序 ───────────────────────────────────────────────────────────────────


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="MK_Base M4 验收指标实算：从 frontmatter 计算指标并按阈值判定",
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="将完整结果写入 _meta/acceptance.json",
    )
    parser.add_argument(
        "--strict-stable",
        action="store_true",
        help="严格模式：额外要求全库所有条目均为 stable（M4 最终验收用）",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    missing_dirs = [
        dirname for dirname in CONTENT_DIRS if not (ROOT / dirname).is_dir()
    ]
    if missing_dirs:
        print(f"❌ 仓库根目录 {ROOT} 下缺少内容目录：{'、'.join(missing_dirs)}")
        print("   请在 MK_Base 仓库根目录运行：python scripts/check_acceptance.py")
        return 1

    scan = scan_content(ROOT)
    main_chapters = discover_main_chapters(ROOT)
    metrics = collect_metrics(ROOT, scan, main_chapters)
    failures, warnings = evaluate(metrics, args.strict_stable)

    report_path: Path | None = ROOT / "_meta" / "acceptance.json" if args.report else None
    print_report(ROOT, metrics, failures, warnings, args.strict_stable, report_path)

    if report_path is not None:
        report = build_json_report(
            ROOT, scan, metrics, failures, warnings, args.strict_stable
        )
        write_json_report(report_path, report)

    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())

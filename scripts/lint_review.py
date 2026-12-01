#!/usr/bin/env python3
"""Compliance linter for XiaoGuoKuangZhai (小果狂摘) review outputs.

Verifies mandatory version header, 20-level scale intro, paragraph summary,
disclaimer presence, and absence of hidden J-axis / journal leakage or banned hype.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_PATTERNS = [
    ("Skill 版本头", r"Skill\s*版本"),
    ("依据规范版本", r"小果狂摘》?\s*v2\.0"),
    ("满级 20 级尺度说明", r"满级\s*20\s*级"),
    ("一段话结论", r"一段话结论"),
    ("V 轴全流程定位(V0–V7)", r"V0.*V5.*V7"),
    ("P 轴全档位定位(P0–P3)", r"P0.*P1.*P2.*P3"),
    ("仅供参考/免责声明", r"(免责声明|仅供参考)"),
]

FORBIDDEN_PATTERNS = [
    ("泄露 J 轴编号", r"(?<![A-Za-z0-9])J[1-8](?![A-Za-z0-9])"),
    ("泄露期刊名 Annals", r"Annals\s+of\s+Mathematics"),
    ("泄露期刊名 Inventiones", r"Inventiones\s+Mathematicae"),
    ("泄露期刊名 JAMS", r"Journal\s+of\s+the\s+AMS"),
    ("禁用碰瓷话术(四大顶刊/稳中)", r"(四大顶刊|稳中顶刊|保底一区|稳中\s*Annals)"),
    ("禁用伪权威话术", r"(菲尔兹奖级|已证实完全无误|官方学术认证|证明成功概率\s*\d+%)"),
]


def lint_text(text: str) -> list[str]:
    errors: list[str] = []
    for name, pattern in REQUIRED_PATTERNS:
        if not re.search(pattern, text, re.IGNORECASE):
            errors.append(f"[MISSING] 缺少必选项：{name}")
    for name, pattern in FORBIDDEN_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            errors.append(f"[FORBIDDEN] 触发禁用红线（{name}）：命中 '{match.group(0)}'")

    c_match = re.search(r"【主轨一】.*C\s*轴", text)
    l_match = re.search(r"【主轨二】.*L\s*轴", text)
    if not c_match or not l_match:
        errors.append("[MISSING] 缺少双轨并列主标识：【主轨一】C 轴 与 【主轨二】L 轴")
    elif c_match.start() > l_match.start():
        errors.append("[ORDER] 违反双轨顺序：C 轴必须排在 L 轴前面")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a XiaoGuoKuangZhai review markdown file.")
    parser.add_argument("file", nargs="?", type=Path, help="Markdown file to check (omit to read stdin)")
    args = parser.parse_args()

    if args.file is not None:
        if not args.file.is_file():
            print(f"[ERROR] File not found: {args.file}", file=sys.stderr)
            return 2
        content = args.file.read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()

    errors = lint_text(content)
    if errors:
        print("XiaoGuoKuangZhai Compliance Lint: FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("XiaoGuoKuangZhai Compliance Lint: PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

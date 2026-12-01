#!/usr/bin/env python3
"""Cross-platform installer for XiaoGuoKuangZhai (小果狂摘) Agent Skill.

Supports Antigravity (agy), OpenAI Codex (codex), Claude Code (claude),
and DeepSeek Harness (dsh) on Windows, macOS, and Linux using stdlib only.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

SKILL_NAME = "xiaoguo-kuangzhai"
REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_SRC = REPO_ROOT / "skills" / SKILL_NAME
VERSION_FILE = REPO_ROOT / "VERSION"

ALL_TARGETS = ("agy", "codex", "claude", "dsh")


def get_target_dir(target: str, workspace: Path | None) -> Path:
    if workspace is not None:
        if target == "claude":
            return workspace / ".claude" / "skills" / SKILL_NAME
        return workspace / ".agents" / "skills" / SKILL_NAME

    home = Path.home()
    mapping = {
        "agy": home / ".gemini" / "config" / "skills" / SKILL_NAME,
        "claude": home / ".claude" / "skills" / SKILL_NAME,
        "codex": home / ".codex" / "skills" / SKILL_NAME,
        "dsh": home / ".agents" / "skills" / SKILL_NAME,
    }
    return mapping[target]


def remove_existing(dest: Path) -> None:
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.exists():
        shutil.rmtree(dest)


def install_one(target: str, dest: Path, mode: str) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    remove_existing(dest)

    if mode == "symlink":
        try:
            os.symlink(SKILL_SRC, dest, target_is_directory=True)
            return f"symlink -> {SKILL_SRC}"
        except OSError as exc:
            # Fallback to copy on Windows without Developer Mode / admin rights
            shutil.copytree(SKILL_SRC, dest)
            return f"copy (symlink fallback: {exc.strerror or exc})"

    shutil.copytree(SKILL_SRC, dest)
    return "copy"


def install_claude_slash_alias(workspace: Path | None, uninstall: bool) -> None:
    """Install/remove a short /xiaoguo slash command alias for Claude Code."""
    cmd_dir = (workspace / ".claude" / "commands") if workspace else (Path.home() / ".claude" / "commands")
    alias_file = cmd_dir / "xiaoguo.md"
    if uninstall:
        if alias_file.exists():
            alias_file.unlink()
            print(f"[REMOVED] claude /xiaoguo   -> {alias_file}")
        return
    cmd_dir.mkdir(parents=True, exist_ok=True)
    alias_file.write_text(
        "---\n"
        "description: 触发《小果狂摘》(XiaoGuoKuangZhai) 双轴成果趣味初评\n"
        "---\n\n"
        "请立即启用并严格遵循 `xiaoguo-kuangzhai` skill 的全部流程、果园大档动态起名规则、满级 20 级尺度说明、隐藏 J 轴铁律与免责声明，对以下目标执行评审：\n\n"
        "$ARGUMENTS\n",
        encoding="utf-8",
    )
    print(f"[OK]      claude /xiaoguo   -> {alias_file} (slash alias)")


def parse_targets(raw: str) -> list[str]:
    items = [t.strip().lower() for t in raw.split(",") if t.strip()]
    if not items or "all" in items:
        return list(ALL_TARGETS)
    invalid = [t for t in items if t not in ALL_TARGETS]
    if invalid:
        raise ValueError(
            f"Unknown target(s): {', '.join(invalid)}. "
            f"Valid options: all, {', '.join(ALL_TARGETS)}"
        )
    # Deduplicate preserving order
    return list(dict.fromkeys(items))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install or uninstall XiaoGuoKuangZhai skill across AI agent harnesses."
    )
    parser.add_argument(
        "--target",
        default="all",
        help="Comma-separated targets: all, agy, codex, claude, dsh (default: all)",
    )
    parser.add_argument(
        "--mode",
        choices=("copy", "symlink"),
        default="copy",
        help="Install mode: copy (default, safest on Windows) or symlink",
    )
    parser.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Optional project workspace root for project-scoped installation",
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Remove installed skill from selected targets",
    )
    args = parser.parse_args()

    if not SKILL_SRC.is_dir():
        print(f"[ERROR] Skill source not found: {SKILL_SRC}", file=sys.stderr)
        return 1

    try:
        targets = parse_targets(args.target)
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    version = VERSION_FILE.read_text(encoding="utf-8").strip() if VERSION_FILE.exists() else "unknown"
    scope = f"workspace ({args.workspace.resolve()})" if args.workspace else "global (~)"
    print(f"XiaoGuoKuangZhai Installer | version={version} | scope={scope}")
    print("-" * 72)

    seen_paths: dict[Path, list[str]] = {}
    for t in targets:
        dest = get_target_dir(t, args.workspace.resolve() if args.workspace else None)
        seen_paths.setdefault(dest, []).append(t)

    for dest, group in seen_paths.items():
        label = ",".join(group)
        if args.uninstall:
            if dest.exists() or dest.is_symlink():
                remove_existing(dest)
                print(f"[REMOVED] {label:<16} -> {dest}")
            else:
                print(f"[SKIP]    {label:<16} -> {dest} (not installed)")
        else:
            detail = install_one(group[0], dest, args.mode)
            print(f"[OK]      {label:<16} -> {dest} ({detail})")

    if "claude" in targets:
        install_claude_slash_alias(args.workspace.resolve() if args.workspace else None, args.uninstall)

    print("-" * 72)
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

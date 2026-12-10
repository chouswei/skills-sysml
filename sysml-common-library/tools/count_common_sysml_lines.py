#!/usr/bin/env python3
"""Line counts for sysml-models/libs/common/**/*.sysml (sorted descending).

Run from the repo root (or pass --repo-root):
  python <skills-dir>/sysml-common-library/tools/count_common_sysml_lines.py --repo-root .

Exit 0. Prints TSV: lines<TAB>relative_path from repo root. Flags when >= soft/hard (keep in sync
with references/scale-policy.md).
"""
from __future__ import annotations

import argparse
from pathlib import Path


def _repo_root() -> Path:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=".", help="repo root that contains sysml-models/ (default: cwd)")
    return Path(ap.parse_args().repo_root).resolve()


def main() -> None:
    root = _repo_root()
    common = root / "sysml-models" / "libs" / "common"
    if not common.is_dir():
        raise SystemExit(f"Missing: {common}")

    rows: list[tuple[int, Path]] = []
    for p in sorted(common.rglob("*.sysml")):
        text = p.read_text(encoding="utf-8", errors="replace")
        n = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
        rows.append((n, p))

    rows.sort(key=lambda x: (-x[0], str(x[1])))
    soft, hard = 1200, 1800
    for n, p in rows:
        rel = p.relative_to(root).as_posix()
        flag = ""
        if n >= hard:
            flag = "\t>=STRONG_SPLIT"
        elif n >= soft:
            flag = "\t>=REVIEW_TRIGGER"
        print(f"{n}\t{rel}{flag}")


if __name__ == "__main__":
    main()

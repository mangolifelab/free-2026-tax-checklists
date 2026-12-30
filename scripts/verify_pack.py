#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify the GitHub checklists pack: counts, files and manifest sha256.

    python3 scripts/verify_pack.py
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errs = []
    idx = json.loads((ROOT / "json" / "index.json").read_text(encoding="utf-8"))
    if idx["checklists"] != 20:
        errs.append("index.json checklists != 20")
    if idx["items"] != 474:
        errs.append("index.json items != 474")
    total = 0
    for c in idx["list"]:
        for rel in (c["markdown"], c["json"], c["csv"]):
            if not (ROOT / rel).exists():
                errs.append(f"missing {rel}")
        j = json.loads((ROOT / c["json"]).read_text(encoding="utf-8"))
        n = sum(len(s["items"]) for s in j["sections"])
        if n != c["items"]:
            errs.append(f"{c['slug']}: json items {n} != index {c['items']}")
        total += n
        if j["license"] != "CC BY 4.0":
            errs.append(f"{c['slug']}: license != CC BY 4.0")
        if "https://pbc.mangolifelab.com/checklists" not in j["source_url"]:
            errs.append(f"{c['slug']}: source_url")
    if total != 474:
        errs.append(f"json total items {total} != 474")
    # manifest sha256
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    for f in mf["files"]:
        p = ROOT / f["path"]
        if not p.exists():
            errs.append(f"manifest: missing {f['path']}")
        elif sha256(p) != f["sha256"]:
            errs.append(f"manifest: sha256 mismatch {f['path']}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for needle in ("CC BY 4.0", "https://pbc.mangolifelab.com/checklists",
                   "https://pbc.mangolifelab.com/free-client-portal",
                   "No AI touches client files", "24-hour free done-for-you checklist setup",
                   "Roll forward prior-year item numbers", "What changed from 2025 to 2026"):
        if needle not in readme:
            errs.append(f"README missing {needle!r}")
    if errs:
        print("[FAIL]", len(errs), "issue(s)")
        for e in errs[:30]:
            print("  -", e)
        return 1
    print(f"[PASS] pack verified: 20 checklists · {total} items · {len(mf['files'])} files sha256 match · CC BY 4.0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

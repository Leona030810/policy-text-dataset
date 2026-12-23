#!/usr/bin/env python3
"""Verify repository PDFs against policy_manifest.csv."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "metadata" / "policy_manifest.csv"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    problems: list[str] = []
    with MANIFEST.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    listed_paths: set[Path] = set()
    for row in rows:
        relative = Path(row["repository_path"])
        listed_paths.add(relative)
        path = ROOT / relative
        if not path.is_file():
            problems.append(f"missing: {relative}")
            continue
        actual_size = path.stat().st_size
        if actual_size != int(row["size_bytes"]):
            problems.append(
                f"size mismatch: {relative} ({actual_size} != {row['size_bytes']})"
            )
        actual_hash = sha256(path)
        if actual_hash != row["sha256"]:
            problems.append(f"SHA-256 mismatch: {relative}")

    actual_paths = {
        path.relative_to(ROOT)
        for path in (ROOT / "data" / "raw" / "pdfs").glob("*.pdf")
    }
    for extra in sorted(actual_paths - listed_paths):
        problems.append(f"unlisted PDF: {extra}")

    if problems:
        print("Verification failed:")
        for problem in problems:
            print(f"- {problem}")
        raise SystemExit(1)

    selected = sum(row["pmc_selected"] == "true" for row in rows)
    print(f"Verification passed: {len(rows)} PDFs, {selected} PMC-selected files.")


if __name__ == "__main__":
    main()

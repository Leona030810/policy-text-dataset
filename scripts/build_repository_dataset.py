#!/usr/bin/env python3
"""Build a GitHub-ready policy PDF dataset without modifying source files."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


def normalized(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def clean_filename(filename: str) -> str:
    """Remove legacy PMC labels while preserving the remaining source name."""
    name = normalized(filename)
    name = re.sub(r"(?<=-)(?:是PMC|否PMC)-", "", name)
    name = re.sub(r"^(?:是PMC|否PMC)-", "", name)
    return name


def title_from_filename(filename: str) -> tuple[str, str]:
    name = clean_filename(filename)
    stem = Path(name).stem
    scope = "未识别"
    for candidate in ("中央", "地方"):
        prefix = candidate + "-"
        if stem.startswith(prefix):
            scope = candidate
            stem = stem[len(prefix) :]
            break
    return normalized(stem.strip()), scope


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def pdf_info(path: Path) -> tuple[bool, int | None, str]:
    tool = shutil.which("pdfinfo")
    if not tool:
        return False, None, "pdfinfo not available"
    result = subprocess.run(
        [tool, str(path)],
        text=True,
        capture_output=True,
        timeout=30,
        check=False,
    )
    if result.returncode != 0:
        error = (result.stderr or result.stdout).strip().replace("\n", " ")
        return False, None, error[:300]
    match = re.search(r"^Pages:\s+(\d+)\s*$", result.stdout, re.MULTILINE)
    return True, int(match.group(1)) if match else None, ""


def pdf_files(directory: Path) -> list[Path]:
    return sorted(
        (
            path
            for path in directory.iterdir()
            if path.is_file()
            and path.suffix.lower() == ".pdf"
            and not path.name.startswith("._")
        ),
        key=lambda path: normalized(path.name),
    )


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-dir", type=Path, required=True)
    parser.add_argument("--pmc-dir", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()

    base_files = pdf_files(args.base_dir)
    pmc_files = pdf_files(args.pmc_dir)
    if not base_files:
        raise SystemExit("No PDF files found in base directory")
    if not pmc_files:
        raise SystemExit("No PDF files found in PMC directory")

    pdf_output = args.output_root / "data" / "raw" / "pdfs"
    metadata_output = args.output_root / "data" / "metadata"
    docs_output = args.output_root / "docs"
    pdf_output.mkdir(parents=True, exist_ok=True)
    metadata_output.mkdir(parents=True, exist_ok=True)
    docs_output.mkdir(parents=True, exist_ok=True)

    existing_pdfs = list(pdf_output.glob("*.pdf"))
    if existing_pdfs:
        raise SystemExit(f"Output PDF directory is not empty: {pdf_output}")

    pmc_by_hash: dict[str, list[str]] = defaultdict(list)
    for path in pmc_files:
        pmc_by_hash[sha256(path)].append(clean_filename(path.name))

    rows: list[dict[str, object]] = []
    base_hashes: list[str] = []
    pdf_errors: list[tuple[str, str]] = []
    for index, source in enumerate(base_files, start=1):
        policy_id = f"POLICY_{index:04d}"
        target_name = policy_id + ".pdf"
        target = pdf_output / target_name
        file_hash = sha256(source)
        base_hashes.append(file_hash)
        valid, pages, error = pdf_info(source)
        if not valid:
            pdf_errors.append((policy_id, error))
        shutil.copy2(source, target)
        title, scope = title_from_filename(source.name)
        selection_names = pmc_by_hash.get(file_hash, [])
        rows.append(
            {
                "policy_id": policy_id,
                "repository_path": f"data/raw/pdfs/{target_name}",
                "source_filename_cleaned": clean_filename(source.name),
                "title": title,
                "scope": scope,
                "pmc_selected": "true" if selection_names else "false",
                "pmc_selection_filename_cleaned": " | ".join(selection_names),
                "page_count": pages if pages is not None else "",
                "size_bytes": source.stat().st_size,
                "sha256": file_hash,
                "pdf_valid": "true" if valid else "false",
            }
        )

    fields = [
        "policy_id",
        "repository_path",
        "source_filename_cleaned",
        "title",
        "scope",
        "pmc_selected",
        "pmc_selection_filename_cleaned",
        "page_count",
        "size_bytes",
        "sha256",
        "pdf_valid",
    ]
    write_csv(metadata_output / "policy_manifest.csv", rows, fields)
    selected_rows = [row for row in rows if row["pmc_selected"] == "true"]
    write_csv(metadata_output / "pmc_selected.csv", selected_rows, fields)

    base_hash_counts = Counter(base_hashes)
    missing_pmc_hashes = sorted(set(pmc_by_hash) - set(base_hashes))
    summary = {
        "base_pdf_count": len(base_files),
        "unique_base_pdf_hashes": len(set(base_hashes)),
        "duplicate_content_groups_in_base": sum(
            1 for count in base_hash_counts.values() if count > 1
        ),
        "pmc_source_pdf_count": len(pmc_files),
        "pmc_selected_matched_count": len(selected_rows),
        "pmc_source_hashes_missing_from_base": len(missing_pmc_hashes),
        "valid_pdf_count": sum(row["pdf_valid"] == "true" for row in rows),
        "invalid_pdf_count": len(pdf_errors),
        "total_size_bytes": sum(int(row["size_bytes"]) for row in rows),
        "largest_file_bytes": max(int(row["size_bytes"]) for row in rows),
        "scope_counts": dict(Counter(str(row["scope"]) for row in rows)),
        "legacy_pmc_labels_removed": True,
    }
    with (metadata_output / "build_summary.json").open("w", encoding="utf-8") as stream:
        json.dump(summary, stream, ensure_ascii=False, indent=2)
        stream.write("\n")

    report_lines = [
        "# 数据质量报告",
        "",
        "## 构建结果",
        "",
        f"- 总政策PDF：{summary['base_pdf_count']}份",
        f"- 内容唯一的总政策PDF：{summary['unique_base_pdf_hashes']}份",
        f"- 总库内部完全重复内容组：{summary['duplicate_content_groups_in_base']}组",
        f"- PMC最终目录PDF：{summary['pmc_source_pdf_count']}份",
        f"- 成功匹配到总库的PMC文件：{summary['pmc_selected_matched_count']}份",
        f"- 未能匹配到总库的PMC文件：{summary['pmc_source_hashes_missing_from_base']}份",
        f"- 可成功解析的PDF：{summary['valid_pdf_count']}份",
        f"- 无法解析的PDF：{summary['invalid_pdf_count']}份",
        f"- 总文件大小：{summary['total_size_bytes'] / 1024 / 1024:.2f} MiB",
        f"- 最大单文件：{summary['largest_file_bytes'] / 1024 / 1024:.2f} MiB",
        "",
        "## 清理说明",
        "",
        "- 已排除macOS生成的 `._*` 伴生文件。",
        "- 已从仓库副本和元数据文件名中移除旧的“是PMC/否PMC”标签。",
        "- PMC最终入选状态只由独立PMC目录与总库PDF的SHA-256匹配结果确定。",
        "- PMC文件未重复复制，仓库通过清单字段引用同一份PDF。",
    ]
    if missing_pmc_hashes:
        report_lines.extend(
            ["", "## 未匹配的PMC文件校验值", ""]
            + [f"- `{value}`" for value in missing_pmc_hashes]
        )
    if pdf_errors:
        report_lines.extend(["", "## PDF解析异常", ""])
        report_lines.extend(f"- `{policy_id}`：{error}" for policy_id, error in pdf_errors)
    (docs_output / "data_quality_report.md").write_text(
        "\n".join(report_lines) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()

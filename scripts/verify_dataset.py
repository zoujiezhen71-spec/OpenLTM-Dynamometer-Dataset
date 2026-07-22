from __future__ import annotations

import argparse
import csv
import hashlib
from dataclasses import dataclass
from pathlib import Path


CARD_LENGTH = 200
EXPECTED_COLUMNS = "WY|DL|GL|ZH"


@dataclass(frozen=True)
class ManifestEntry:
    path: Path
    bytes: int
    sha256: str
    rows: int
    cards: int
    columns: str


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def count_csv(path: Path) -> tuple[int, str]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        columns = "|".join(next(reader))
        rows = sum(1 for _ in reader)
    return rows, columns


def load_manifest(path: Path) -> list[ManifestEntry]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        return [
            ManifestEntry(
                path=Path(row["path"]),
                bytes=int(row["bytes"]),
                sha256=row["sha256"],
                rows=int(row["rows"]),
                cards=int(row["cards"]),
                columns=row["columns"],
            )
            for row in rows
        ]


def verify_entry(root: Path, entry: ManifestEntry) -> None:
    path = root / entry.path
    if not path.is_file():
        raise FileNotFoundError(path)
    rows, columns = count_csv(path)
    actual = (path.stat().st_size, sha256(path), rows, rows // CARD_LENGTH, columns)
    expected = (entry.bytes, entry.sha256, entry.rows, entry.cards, entry.columns)
    if actual != expected:
        raise ValueError(f"Manifest mismatch for {entry.path}: {actual} != {expected}")
    print(f"OK {entry.path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify extracted dynamometer dataset files.")
    parser.add_argument("--dataset-root", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=Path("manifest.csv"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    entries = load_manifest(args.manifest)
    if any(entry.columns != EXPECTED_COLUMNS for entry in entries):
        raise ValueError("Manifest contains an unexpected CSV schema")
    for entry in entries:
        verify_entry(args.dataset_root, entry)
    print(f"Verified {len(entries)} files")


if __name__ == "__main__":
    main()

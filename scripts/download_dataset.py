from __future__ import annotations

import argparse
import hashlib
import urllib.request
from pathlib import Path


REPOSITORY = "zoujiezhen71-spec/Dynamometer-Dataset"
VERSION = "v1.0.0"
ASSETS = (
    "dynamometer-stage1-normal-v1.0.0.zip",
    "dynamometer-stage2-gan-split-v1.0.0.zip",
    "dynamometer-ablation-sample-all-v1.0.0.zip",
    "dynamometer-cross-well-v1.0.0.zip",
)
CHECKSUM_FILE = "SHA256SUMS.txt"


def release_url(asset: str) -> str:
    return f"https://github.com/{REPOSITORY}/releases/download/{VERSION}/{asset}"


def download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {url}")
    urllib.request.urlretrieve(url, destination)


def load_checksums(path: Path) -> dict[str, str]:
    checksums: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        checksums[name.lstrip(" *")] = digest
    return checksums


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(path: Path, expected: str) -> None:
    actual = sha256(path)
    if actual != expected:
        raise ValueError(f"Checksum mismatch for {path.name}: {actual} != {expected}")
    print(f"Verified {path.name}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download the dynamometer dataset release.")
    parser.add_argument("--output-dir", type=Path, default=Path("release-data"))
    parser.add_argument("--asset", choices=("all", *ASSETS), default="all")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    checksum_path = args.output_dir / CHECKSUM_FILE
    download(release_url(CHECKSUM_FILE), checksum_path)
    checksums = load_checksums(checksum_path)
    selected = ASSETS if args.asset == "all" else (args.asset,)
    for asset in selected:
        destination = args.output_dir / asset
        download(release_url(asset), destination)
        verify(destination, checksums[asset])


if __name__ == "__main__":
    main()

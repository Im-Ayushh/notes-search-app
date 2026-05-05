from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path


SUPPORTED_EXTENSIONS = {".md", ".txt"}


@dataclass
class SearchResult:
    file: Path
    line_number: int
    line: str


def iter_note_files(folder: Path) -> list[Path]:
    return sorted(
        path
        for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def note_has_tag(path: Path, tag: str) -> bool:
    normalized = tag if tag.startswith("#") else f"#{tag}"
    text = path.read_text(encoding="utf-8").lower()
    return normalized.lower() in text


def search_notes(folder: Path, keyword: str, tag: str | None = None) -> list[SearchResult]:
    keyword_lower = keyword.lower()
    results: list[SearchResult] = []

    for path in iter_note_files(folder):
        if tag and not note_has_tag(path, tag):
            continue

        lines = path.read_text(encoding="utf-8").splitlines()
        for index, line in enumerate(lines, start=1):
            if keyword_lower in line.lower():
                results.append(SearchResult(file=path, line_number=index, line=line.strip()))

    return results


def print_results(results: list[SearchResult]) -> None:
    if not results:
        print("No matches found.")
        return

    for result in results:
        print(f"{result.file}:{result.line_number}: {result.line}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search Markdown and text notes.")
    parser.add_argument("folder", type=Path)
    parser.add_argument("keyword")
    parser.add_argument("--tag", help="Only search notes containing this tag.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    print_results(search_notes(args.folder, args.keyword, args.tag))


if __name__ == "__main__":
    main()

"""Aurora CSV Voyage helpers and CLI entry point."""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, Tuple


@dataclass
class ColumnSummary:
    name: str
    sample_values: Sequence[str]
    unique_count: int
    empty_count: int
    type_hint: str
    top_values: Sequence[Tuple[str, int]]
    oddballs: Sequence[str]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Aurora CSV Voyage helps you narrate the shape of a CSV before you dive deeper.",
    )
    parser.add_argument("csv", type=Path, help="Path to the CSV file to inspect")
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Number of sample values to keep in each column summary",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Mute logging that is only meant for workflow notes",
    )
    return parser.parse_args()


def load_rows(csv_path: Path) -> list[dict[str, str]]:
    """Load rows from a CSV file and return them as dictionaries."""
    with csv_path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return [row for row in reader]


def summarize_columns(rows: Iterable[dict[str, str]], limit: int) -> list[ColumnSummary]:
    """Summarize each column using the rows provided."""
    rows = list(rows)
    if not rows:
        return []

    names = rows[0].keys()
    summaries: list[ColumnSummary] = []

    for name in names:
        values = [row.get(name, "") for row in rows]
        nonempty = [val for val in values if val]
        unique = len(set(values))
        sample = [val for val in values if val][:limit]
        type_hint = infer_column_type(nonempty)
        top_values = Counter(values).most_common(3)
        oddballs = identify_oddballs(values)
        summaries.append(
            ColumnSummary(
                name=name,
                sample_values=sample,
                unique_count=unique,
                empty_count=len(values) - len(nonempty),
                type_hint=type_hint,
                top_values=top_values,
                oddballs=oddballs,
            )
        )

    return summaries


def record_session(csv_path: Path, summaries: Sequence[ColumnSummary]) -> None:
    """Write a quick note so the user can remember what Aurora found."""
    log_path = csv_path.parent / "aurora-notes.log"
    with log_path.open("a", encoding="utf8") as log_file:
        log_file.write(f"Analyzed {csv_path.name} with {len(summaries)} columns.\n")


def report(summaries: Sequence[ColumnSummary], quiet: bool) -> None:
    """Print the column summaries to stdout."""
    if not summaries:
        print("No rows detected, nothing to summarize.")
        return

    for summary in summaries:
        if quiet:
            continue
        print(f"Column: {summary.name}")
        print(f"  Type hint: {summary.type_hint}")
        print(f"  Unique values: {summary.unique_count}")
        print(f"  Missing entries: {summary.empty_count}")
        if summary.sample_values:
            print(f"  Sampled: {', '.join(summary.sample_values)}")
        if summary.top_values:
            top = ', '.join(f"{value} ({count})" for value, count in summary.top_values)
            print(f"  Top values: {top}")
            histogram = render_value_histogram(summary.top_values)
            if histogram:
                print(f"  Histogram: {histogram}")
        if summary.oddballs:
            print(f"  Oddballs: {', '.join(summary.oddballs)}")
        print()


def infer_column_type(values: Sequence[str]) -> str:
    """Guess if values behave like ints, floats, or plain text."""
    if not values:
        return \"empty\"

    for label, converter in ((\"int\", int), (\"float\", float)):
        try:
            for value in values:
                converter(value)
        except ValueError:
            continue
        else:
            return label

    return \"text\"


def identify_oddballs(values: Sequence[str]) -> Sequence[str]:
    """Return values that are very rare in the observed column."""
    if not values:
        return []

    counts = Counter(values)
    threshold = max(1, len(values) // 15)
    oddballs = [value for value, count in counts.items() if count <= threshold]
    return oddballs[:5]


def render_value_histogram(top_values: Sequence[Tuple[str, int]], width: int = 20) -> str:
    """Render a tiny histogram that can live on a single line."""
    if not top_values:
        return ""

    max_count = max(count for _, count in top_values)
    if max_count == 0:
        return ""

    bars = []
    for value, count in top_values:
        length = max(1, int((count / max_count) * width))
        bars.append(f"{value}: {'█' * length}")

    return " | ".join(bars)


def main() -> None:
    args = parse_args()
    if not args.csv.exists():
        raise SystemExit(f"File not found: {args.csv}")

    rows = load_rows(args.csv)
    summaries = summarize_columns(rows, args.limit)
    report(summaries, args.quiet)
    record_session(args.csv, summaries)


if __name__ == "__main__":
    main()

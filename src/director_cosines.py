"""Minimal deterministic direction-cosine feature calculator.

This script is intentionally small. It is a reference implementation for review,
not a validated medical algorithm.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


NORMAL_THRESHOLD = 0.5
CRITICAL_THRESHOLD = 0.8


def safe_float(value: str) -> float | None:
    try:
        if value is None or value == "":
            return None
        return float(value)
    except ValueError:
        return None


def classify_lateral_dominance(lateral_dominance: float | None) -> str:
    if lateral_dominance is None:
        return "UNKNOWN"
    if lateral_dominance >= CRITICAL_THRESHOLD:
        return "CRITICAL_CANDIDATE"
    if lateral_dominance >= NORMAL_THRESHOLD:
        return "WARNING"
    return "NORMAL"


def compute_row(row: dict[str, str]) -> dict[str, str]:
    axis_v = safe_float(row.get("axis_v", ""))
    axis_m = safe_float(row.get("axis_m", ""))
    axis_a = safe_float(row.get("axis_a", ""))

    if axis_v is None or axis_m is None or axis_a is None:
        return {
            **row,
            "magnitude": "",
            "w1": "",
            "w2": "",
            "w3": "",
            "lateral_dominance": "",
            "candidate_regime": "UNKNOWN",
            "warning": "missing_axis",
        }

    magnitude = math.sqrt(axis_v * axis_v + axis_m * axis_m + axis_a * axis_a)
    if magnitude == 0:
        return {
            **row,
            "magnitude": "0",
            "w1": "",
            "w2": "",
            "w3": "",
            "lateral_dominance": "",
            "candidate_regime": "UNKNOWN",
            "warning": "zero_magnitude",
        }

    w1 = axis_v / magnitude
    w2 = axis_m / magnitude
    w3 = axis_a / magnitude
    lateral_dominance = abs(w2)

    return {
        **row,
        "magnitude": f"{magnitude:.10f}",
        "w1": f"{w1:.10f}",
        "w2": f"{w2:.10f}",
        "w3": f"{w3:.10f}",
        "lateral_dominance": f"{lateral_dominance:.10f}",
        "candidate_regime": classify_lateral_dominance(lateral_dominance),
        "warning": "",
    }


def process_csv(input_path: Path, output_path: Path) -> int:
    with input_path.open("r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        required = {"axis_v", "axis_m", "axis_a"}
        missing = sorted(required.difference(reader.fieldnames or []))
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")

        rows = [compute_row(row) for row in reader]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else list(reader.fieldnames or [])
    for extra in [
        "magnitude",
        "w1",
        "w2",
        "w3",
        "lateral_dominance",
        "candidate_regime",
        "warning",
    ]:
        if extra not in fieldnames:
            fieldnames.append(extra)

    with output_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    count = process_csv(args.input, args.output)
    print(f"processed_rows={count}")


if __name__ == "__main__":
    main()


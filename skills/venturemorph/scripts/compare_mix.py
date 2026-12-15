#!/usr/bin/env python3
"""Split a change in a binary outcome rate into segment-rate and mix changes."""

import argparse
import csv
from fractions import Fraction
import json
from pathlib import Path
import re


HEADER = ["segment", "before_events", "before_eligible", "after_events", "after_eligible"]


def read_counts(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("Expected header " + ",".join(HEADER))
    groups = {}
    seen = set()
    for row in rows:
        if len(row) != len(HEADER):
            raise ValueError("Expected five fields on line {}".format(rows.line_num))
        label = row[0].strip()
        if not label or label.casefold() in seen:
            raise ValueError("Blank or repeated segment on line {}".format(rows.line_num))
        seen.add(label.casefold())
        if any(not re.fullmatch(r"[0-9]{1,16}", value) for value in row[1:]):
            raise ValueError("Expected four unsigned integer counts on line {}".format(rows.line_num))
        counts = tuple(map(int, row[1:]))
        for events, eligible in (counts[:2], counts[2:]):
            if not eligible or events > eligible:
                raise ValueError("Need 0 <= events <= eligible and positive exposure in both periods "
                                 "on line {}".format(rows.line_num))
        groups[label] = counts
    totals = groups.pop("total", None)
    if totals is None or len(groups) < 2:
        raise ValueError("Provide an independent total row and at least two matched segments")
    if tuple(map(sum, zip(*groups.values()))) != totals:
        raise ValueError("Segment counts do not reconcile with the total row")
    return totals, groups


def compare(stream):
    totals, groups = read_counts(stream)
    old, new = Fraction(*totals[:2]), Fraction(*totals[2:])
    overall = new - old
    within = mix = Fraction()
    reversal = True
    segments = []
    for label, (x0, n0, x1, n1) in groups.items():
        p0, p1 = Fraction(x0, n0), Fraction(x1, n1)
        w0, w1 = Fraction(n0, totals[1]), Fraction(n1, totals[3])
        # Equal weight for each period. Keep exact ratios through the sign test.
        within += (p1 - p0) * (w0 + w1) / 2
        mix += (w1 - w0) * (p0 + p1) / 2
        reversal = reversal and overall * (p1 - p0) < 0
        segments.append({
            "segment": label,
            "before_share_pct": float(100 * w0), "after_share_pct": float(100 * w1),
            "before_rate_pct": float(100 * p0), "after_rate_pct": float(100 * p1),
            "change_pp": float(100 * (p1 - p0)),
        })
    return {
        "scope": "Descriptive comparison only. Check eligibility, exposure and uncertainty separately.",
        "before_rate_pct": float(100 * old), "after_rate_pct": float(100 * new),
        "change_pp": float(100 * overall),
        "within_segments_pp": float(100 * within), "audience_mix_pp": float(100 * mix),
        "strict_reversal": reversal,
        "segments": segments,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="UTF-8 CSV with total and matched segment counts")
    args = parser.parse_args()
    try:
        with args.csv_path.open(encoding="utf-8-sig", newline="") as stream:
            result = compare(stream)
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

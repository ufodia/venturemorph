"""Compare two fixed outcome counts while only A's staff-hours vary."""

import argparse
from fractions import Fraction
import json
import re


def _quantity(value, hours=False):
    text = str(value)
    pattern = r"[0-9]{1,13}(?:\.[0-9]{1,6})?" if hours else r"[0-9]{1,13}"
    if re.fullmatch(pattern, text):
        number = Fraction(text)
        if number <= 10**12 and (not hours or number > 0):
            return number
    kind = "positive staff-hours with up to six decimal places" if hours else "nonnegative whole outcomes"
    raise ValueError("use {} up to 10^12".format(kind))


def compare_effort(a_outcomes, low, high, b_outcomes, b_hours):
    """Compare matched scenarios. Rates and hours are exact rational strings."""
    a = _quantity(a_outcomes)
    low, high = (_quantity(value, hours=True) for value in (low, high))
    if low > high:
        raise ValueError("A's minimum hours must not exceed its maximum")
    b_rate = _quantity(b_outcomes) / _quantity(b_hours, hours=True)

    def endpoint(hours):
        rate = a / hours
        lead = "A" if rate > b_rate else "B" if rate < b_rate else "tie"
        return {"a_hours": str(hours), "a_per_hour": str(rate), "lead": lead}

    first, last = endpoint(low), endpoint(high)
    # With a fixed outcome count, A's rate cannot increase as its effort rises.
    left, right = first["lead"], last["lead"]
    if left == right:
        comparison = left
    elif "tie" in (left, right):
        comparison = (right if left == "tie" else left) + "_or_tie"
    else:
        comparison = "reverses"
    tie = a / b_rate if b_rate else None
    return {
        "endpoints": [first, last],
        "b_per_hour": str(b_rate),
        "comparison": comparison,
        "tie_at_a_hours": str(tie) if tie is not None and low <= tie <= high else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--same-basis", action="store_true", required=True,
                        help="confirm both plans are feasible and count equal-quality outcomes "
                             "for the same audience and period per staff-hour")
    parser.add_argument("--a-outcomes", required=True, help="fixed outcome count for plan A")
    parser.add_argument("--a-hours", nargs=2, metavar=("MIN", "MAX"), required=True,
                        help="inclusive range of total staff-hours for A")
    parser.add_argument("--b-outcomes", required=True, help="fixed outcome count for plan B")
    parser.add_argument("--b-hours", required=True, help="fixed total staff-hours for B")
    args = parser.parse_args()
    try:
        report = compare_effort(args.a_outcomes, *args.a_hours, args.b_outcomes, args.b_hours)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

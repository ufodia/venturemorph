"""Bound support for a binary survey item in one fixed, unweighted cohort."""

import argparse
import json


MAX_COUNT = 10**12


def whole_number(value):
    if not value.isascii() or not value.isdecimal() or len(value) > 13:
        raise argparse.ArgumentTypeError("use a whole number from 0 to 1000000000000")
    return int(value)


def survey_bounds(eligible, invited, responses, yes, threshold):
    """Compare counts exactly. Percentages are rounded only for presentation."""
    if not (0 < invited <= eligible <= MAX_COUNT and 0 <= yes <= responses <= invited):
        raise ValueError("require 0 <= yes <= responses <= invited <= eligible <= 10^12 "
                         "and at least one invitation")
    if not 1 <= threshold <= 100:
        raise ValueError("use a threshold from 1 to 100 percent of eligible accounts")

    no = responses - yes
    required = (eligible * threshold + 99) // 100
    if yes >= required:
        decision = "met"
    elif eligible - no < required:
        decision = "unreachable"
    else:
        decision = "unresolved"

    def limits(size):
        return {
            "size": size,
            "min_yes": yes,
            "max_yes": size - no,
            "min_percent": round(100 * yes / size, 2),
            "max_percent": round(100 * (size - no) / size, 2),
        }

    return {
        "yes": yes,
        "no": no,
        "unanswered": invited - responses,
        "uninvited": eligible - invited,
        "respondent_percent": round(100 * yes / responses, 2) if responses else None,
        "invited": limits(invited),
        "eligible": limits(eligible),
        "threshold_percent": threshold,
        "required_yes": required,
        "decision": decision,
        "yes_needed": required - yes if decision == "unresolved" else None,
        "no_needed": eligible - no - required + 1 if decision == "unresolved" else None,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Bound possible yes votes for one fixed cohort. Count each account once.",
        allow_abbrev=False)
    for key, help_text in (
        ("eligible", "all eligible accounts, including those never invited"),
        ("invited", "unique eligible accounts invited (at least one)"),
        ("responses", "valid answers to this item, yes plus no"),
        ("yes", "affirmative answers among those responses"),
        ("threshold", "minimum support among all eligible accounts, whole percent 1-100"),
    ):
        parser.add_argument("--" + key, type=whole_number, required=True, help=help_text)
    args = parser.parse_args()
    try:
        report = survey_bounds(**vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

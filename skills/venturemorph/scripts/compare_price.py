"""Count the paid units needed to preserve revenue and contribution after repricing."""

import argparse
import json
import re


def _whole(value):
    text = str(value)
    if not re.fullmatch(r"[0-9]{1,7}", text):
        raise ValueError("use whole counts and money in one common whole scale (0 to 9999999)")
    return int(text)


def compare_price(units, price, cost, new_price, new_cost, capacity=None):
    """Assume one offer with constant variable costs per unit under each price."""
    units, price, cost, new_price, new_cost = map(_whole, (units, price, cost, new_price, new_cost))
    if not units or price <= cost:
        raise ValueError("the baseline needs paid units and a positive contribution per unit")
    if capacity is not None:
        capacity = _whole(capacity)

    def threshold(target, per_unit):
        required = (target + per_unit - 1) // per_unit if per_unit > 0 else None
        if required is None:
            status = "unreachable"
        elif capacity is None:
            status = "capacity_unknown"
        elif required > capacity:
            status = "above_capacity"
        else:
            status = "within_capacity"
        return {
            "baseline": target,
            "proposed_per_unit": per_unit,
            "minimum_units": required,
            "status": status,
            "delta_at_capacity": None if capacity is None else capacity * per_unit - target,
        }

    return {
        "capacity": capacity,
        "revenue": threshold(units * price, new_price),
        "contribution": threshold(units * (price - cost), new_price - new_cost),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--same-basis", action="store_true", required=True,
                        help="confirm a full switch for one comparable offering and period, "
                             "unchanged fixed costs and a common money scale")
    parser.add_argument("--current", nargs=3, required=True, metavar=("UNITS", "PRICE", "VARIABLE_COST"))
    parser.add_argument("--proposed", nargs=2, required=True, metavar=("PRICE", "VARIABLE_COST"))
    parser.add_argument("--capacity", help="maximum units serviceable under the proposal")
    args = parser.parse_args()
    try:
        report = compare_price(*args.current, *args.proposed, capacity=args.capacity)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

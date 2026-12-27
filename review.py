"""Turn a CSV of measurements into a traceable review queue."""
import csv
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path
import argparse

GRAMS = {"kg": Decimal(1000), "g": Decimal(1), "mg": Decimal("0.001")}


def check(raw, unit):
    """Return a normalised mass and a review reason, keeping unknowns unresolved."""
    unit = unit.strip().lower()
    if unit not in GRAMS:
        return "", "unknown unit" if unit else "missing unit"
    if "," in raw:
        return "", "ambiguous separator"
    try:
        value = Decimal(raw.strip())
    except InvalidOperation:
        return "", "invalid number"
    if not value.is_finite() or value < 0 or value > Decimal("1e12"):
        return "", "outside demo range"
    if value and value.as_tuple().exponent < -12:
        return "", "precision outside demo range"
    with localcontext() as ctx:
        ctx.prec = max(28, len(value.as_tuple().digits) + 4)
        return format((value * GRAMS[unit]).normalize(), "f") if value else "0", ""


def review(source, destination):
    with Path(source).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["item", "value", "unit"]:
            raise ValueError("Expected the columns item,value,unit in that order")
        with Path(destination).open("x", newline="", encoding="utf-8") as output:
            writer = csv.writer(output)
            writer.writerow(["record", "item", "original_value", "original_unit",
                             "grams", "status", "reason"])
            for index, row in enumerate(reader, start=1):
                if None in row or None in row.values():
                    raise ValueError(f"Malformed record {index}")
                grams, reason = check(row["value"], row["unit"])
                writer.writerow([index, row["item"], row["value"], row["unit"],
                                 grams, "review" if reason else "converted", reason])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    args = parser.parse_args()
    review(args.source, args.destination)

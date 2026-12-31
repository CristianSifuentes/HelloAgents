"""Command-line interface: python -m split_bill 60 Ana Luis:2 Marta (weight after ":" is optional)"""

import sys

from split_bill.core import format_euros, parse_amount, parse_person, split

USAGE = "Uso: python -m split_bill IMPORTE PERSONA[:PESO] [PERSONA[:PESO] ...]"


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if len(argv) < 2:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        total = parse_amount(argv[0])
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    try:
        parsed = [parse_person(arg) for arg in argv[1:]]
        shares = split(total, [name for name, _ in parsed], [weight for _, weight in parsed])
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    for person, cents in shares.items():
        print(f"{person}: {format_euros(cents)}")
    return 0

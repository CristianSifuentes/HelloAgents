"""Core logic for splitting a bill. Money is always handled in cents (int)."""

from decimal import Decimal, InvalidOperation


def parse_amount(text):
    """Convert "12,50" or "12.5" into cents (int). Raises ValueError if invalid."""
    normalized = text.strip().replace(",", ".")
    try:
        value = Decimal(normalized)
    except InvalidOperation:
        raise ValueError(f"Importe no válido: {text!r}") from None
    if not value.is_finite() or value < 0:
        raise ValueError(f"Importe no válido: {text!r}")
    cents = value * 100
    if cents != cents.to_integral_value():
        raise ValueError(f"Importe con más de dos decimales: {text!r}")
    return int(cents)


def split(total, people):
    """Return a dict with what each person pays, in cents.

    Leftover cents go one by one to the first people in the list.
    """
    if not people:
        raise ValueError("Hace falta al menos una persona.")
    share, leftover = divmod(total, len(people))
    return {person: share + (1 if i < leftover else 0) for i, person in enumerate(people)}


def format_euros(cents):
    """Format cents as "12,50 €"."""
    return f"{cents // 100},{cents % 100:02d} €"

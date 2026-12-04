"""Turns what the user typed into a safe number."""

MAX_CALORIES = 10000
MAX_WATER = 50


class ValidationError(ValueError):
    """Raised when the user's input is not usable."""


def parse_amount(text: str, maximum: int = MAX_CALORIES) -> int:
    """Convert text to a whole number from 0 to `maximum`.

    Empty text counts as 0. Anything else invalid raises ValidationError.
    """
    text = text.strip()
    if text == "":
        return 0
    try:
        value = int(text)
    except ValueError:
        raise ValidationError(f"'{text}' is not a whole number") from None
    if value < 0:
        raise ValidationError("number cannot be negative")
    if value > maximum:
        raise ValidationError(f"number cannot be more than {maximum}")
    return value
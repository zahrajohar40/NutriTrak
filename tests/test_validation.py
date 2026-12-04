import pytest

from nutritrak.validation import ValidationError, parse_amount


def test_valid_number():
    assert parse_amount("350") == 350


def test_spaces_are_trimmed():
    assert parse_amount("  42  ") == 42


def test_empty_input_is_zero():
    assert parse_amount("") == 0
    assert parse_amount("   ") == 0


@pytest.mark.parametrize("bad", ["abc", "3.5", "1e9", "-", "12abc"])
def test_non_numbers_are_rejected(bad):
    with pytest.raises(ValidationError):
        parse_amount(bad)


def test_negative_is_rejected():
    with pytest.raises(ValidationError):
        parse_amount("-5")


def test_too_large_is_rejected():
    with pytest.raises(ValidationError):
        parse_amount("10001")


def test_maximum_itself_is_allowed():
    assert parse_amount("10000") == 10000


def test_custom_maximum_is_respected():
    with pytest.raises(ValidationError):
        parse_amount("51", maximum=50)
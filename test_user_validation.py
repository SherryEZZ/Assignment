# test_user_validation.py
# Unit tests covering all cases specified in the assignment.
# Framework: pytest (parametrized). Works with: pytest -v
import pytest
from user_validation import UserValidation


# ---------------- Email ----------------
@pytest.mark.parametrize("case,input_value,expected", [
    ("valid_format", "user@example.com", True),
    ("missing_at", "userexample.com", False),
    ("missing_domain", "user@", False),
    ("invalid_tld", "user@mail.c", False),
    ("with_subdomain", "user@mail.company.com", True),
    ("with_special_characters", "ramy.gomaa_21@mail.co", True),
    ("uppercase", "USER@MAIL.COM", True),
    ("with_space", "user name@mail.com", False),
    ("empty", "", False),
    ("none", None, False),
])
def test_validate_email(case, input_value, expected):
    # Arrange is done via parameters
    # Act
    result = UserValidation.validate_email(input_value)
    # Assert
    assert result == expected, f"Email case '{case}' failed"


# ---------------- Username ----------------
_TOO_LONG = "ramygomaaisaverylongusername"  # > 20 chars
@pytest.mark.parametrize("case,input_value,expected", [
    ("valid", "ramy_gomaa", True),
    ("too_short", "ab", False),
    ("too_long", _TOO_LONG, False),
    ("with_spaces", "ramy gomaa", False),
    ("with_symbols", "ramy@123", False),
    ("with_digits", "ramy123", True),
    ("empty", "", False),
    ("none", None, False),
])
def test_validate_username(case, input_value, expected):
    result = UserValidation.validate_username(input_value)
    assert result == expected, f"Username case '{case}' failed"


# ---------------- Egyptian Phone Number ----------------
@pytest.mark.parametrize("case,input_value,expected", [
    ("vodafone_local", "01012345678", True),
    ("orange_local", "01234567890", True),
    ("etisalat_local", "01198765432", True),
    ("we_local", "01555555555", True),
    ("vodafone_cc", "201012345678", True),
    ("orange_cc", "201234567890", True),
    ("invalid_prefix", "01812345678", False),
    ("too_short", "0101234567", False),
    ("too_long", "010123456789", False),
    ("contains_characters", "01012abc678", False),
    ("empty", "", False),
    ("none", None, False),
])
def test_validate_phone_number(case, input_value, expected):
    result = UserValidation.validate_phone_number(input_value)
    assert result == expected, f"Phone number case '{case}' failed"


# ---------------- Egyptian National ID ----------------
@pytest.mark.parametrize("case,input_value,expected", [
    ("valid", "29812251234567", True),
    ("too_short", "2981225123456", False),
    ("too_long", "298122512345678", False),
    ("contains_letters", "2981225AB34567", False),
    ("invalid_century", "19812251234567", False),
    ("invalid_month", "29813251234567", False),
    ("invalid_day", "29812323234567", False),
    ("invalid_governorate_00", "29812380034567", False),
    ("empty", "", False),
    ("none", None, False),
])
def test_validate_national_id(case, input_value, expected):
    result = UserValidation.validate_national_id(input_value)
    assert result == expected, f"National ID case '{case}' failed"

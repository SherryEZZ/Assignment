"""
User Validation Feature — Python implementation

Implements:
- validate_email
- validate_username
- validate_phone_number (Egypt)
- validate_national_id (Egypt)

All functions are pure and safe: they return False on None/invalid types.
"""
import re
from datetime import date


class UserValidation:
    @staticmethod
    def _is_str(s) -> bool:
        return isinstance(s, str)

    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validates if the provided email is in a proper format.
        Rules aligned with the assignment test cases:
        - must contain exactly one "@"
        - no spaces
        - TLD must be at least 2 letters
        - allow subdomains and common local-part characters ._%+-
        """
        if not UserValidation._is_str(email):
            return False
        email = email.strip()
        if not email or " " in email:
            return False
        # Simple, robust RFC-lite email regex that fits the test cases
        pattern = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
        return bool(pattern.fullmatch(email))

    @staticmethod
    def validate_username(username: str) -> bool:
        """
        Validates username (3–20 chars, letters/numbers/underscore only).
        """
        if not UserValidation._is_str(username):
            return False
        username = username.strip()
        if not (3 <= len(username) <= 20):
            return False
        return bool(re.fullmatch(r"[A-Za-z0-9_]+", username))

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        """
        Validates Egyptian phone number.
        Accepted forms (digits only; no separators):
        - Local format: 11 digits starting with 010 / 011 / 012 / 015
        - Country code format: 12 digits starting with 2010 / 2011 / 2012 / 2015
        """
        if not UserValidation._is_str(phone):
            return False
        phone = phone.strip()
        if not phone.isdigit():
            return False

        # 11-digit local format
        if re.fullmatch(r"01[0125]\d{8}", phone):
            return True

        # 12-digit country code format (no plus sign in the tests)
        if re.fullmatch(r"201[0125]\d{8}", phone):
            return True

        return False

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        """
        Validates Egyptian national ID (14 digits with valid date and governorate code).

        Structure: C YY MM DD GG SSSS V
        - C: century (2 for 1900–1999, 3 for 2000–2099)
        - YY/MM/DD: valid Gregorian date
        - GG: governorate code (01–88 inclusive; "00" invalid)
        - SSSS: serial (any 4 digits)
        - V: checksum (ignored here; not required by assignment tests)
        """
        if not UserValidation._is_str(national_id):
            return False
        nid = national_id.strip()
        if not (len(nid) == 14 and nid.isdigit()):
            return False

        century_digit = nid[0]
        if century_digit not in ("2", "3"):
            return False

        yy = int(nid[1:3])
        mm = int(nid[3:5])
        dd = int(nid[5:7])
        gg = int(nid[7:9])

        # Construct full year from century
        year = (1900 + yy) if century_digit == "2" else (2000 + yy)

        # Validate calendar date (handles leap years & month/day ranges)
        try:
            date(year, mm, dd)
        except ValueError:
            return False

        # Governorate code: 01–88 (00 invalid). This broad check matches the assignment.
        if not (1 <= gg <= 88):
            return False

        return True

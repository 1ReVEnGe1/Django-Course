import re

from animals import Animal
from exceptions import (
    InvalidPhoneError,
    InvalidNationalIDError
)

PHONE_PATTERN = re.compile(r"09[0-9]{9}")
NATIONAL_ID_PATTERN = re.compile(r"[0-9]{10}")


def validate_animal(animal):
    """Validate that the object is an Animal instance."""

    if not isinstance(animal, Animal):
        raise TypeError("Invalid animal.")


def validate_phone(phone):
    """Validate Iranian mobile number format."""

    if not isinstance(phone, str):
        raise TypeError("Phone number must be a string.")

    if not PHONE_PATTERN.fullmatch(phone):
        raise InvalidPhoneError(
            "Phone number must contain 11 digits and start with 09."
        )


def validate_national_id(national_id):
    """Validate Iranian national ID format."""

    if not isinstance(national_id, str):
        raise TypeError("National ID must be a string.")

    if not NATIONAL_ID_PATTERN.fullmatch(national_id):
        raise InvalidNationalIDError(
            "National ID must contain exactly 10 digits."
        )

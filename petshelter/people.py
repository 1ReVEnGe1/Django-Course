from validators import validate_animal, validate_phone, validate_national_id
from exceptions import (
    DuplicateAnimalError,
    MaximumAdoptionReachedError,
    AnimalNotFoundError
)


class Adopter:
    MAX_ADOPTED_ANIMALS = 9

    def __init__(self, name, phone, national_id):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Adopter name is required.")
        self.name = name.strip()
        self.phone = phone
        self.national_id = national_id
        self._adopted_animals = []

    def _add_animal(self, animal):
        validate_animal(animal)

        if animal in self._adopted_animals:
            raise DuplicateAnimalError("Animal is already registered with this adopter.")

        if not self.can_adopt:
            raise MaximumAdoptionReachedError(f"Maximum adoption limit of {self.MAX_ADOPTED_ANIMALS} animals reached.")

        self._adopted_animals.append(animal)

    def _remove_animal(self, animal):
        validate_animal(animal)

        if animal not in self._adopted_animals:
            raise AnimalNotFoundError(f"{animal} is not registered with this adopter.")

        self._adopted_animals.remove(animal)

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, phone):
        validate_phone(phone)
        self._phone = phone

    @property
    def national_id(self):
        return self._national_id

    @national_id.setter
    def national_id(self, value):
        validate_national_id(value)
        self._national_id = value

    @property
    def adopted_animals(self):
        return tuple(self._adopted_animals)

    @property
    def adoption_count(self):
        return len(self._adopted_animals)

    @property
    def can_adopt(self):
        return self.adoption_count < self.MAX_ADOPTED_ANIMALS

    def __repr__(self):
        return f"Adopter(name={self.name!r}, adoption_count={self.adoption_count})"

    def __str__(self):
        return f"{self.name} ({self.adoption_count}/{self.MAX_ADOPTED_ANIMALS} animals)"

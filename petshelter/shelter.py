from decorators import log_operation
from validators import validate_animal
from people import Adopter

from exceptions import (
    DuplicateAnimalError,
    AnimalNotFoundError,
    AnimalAlreadyAdoptedError,
    MaximumAdoptionReachedError,
    AnimalNotAdoptedError,
    InvalidSearchQueryError
)


class Shelter:
    def __init__(self):
        self._animals = []

    @log_operation
    def add_animal(self, animal):
        """Add animal to the animals list."""

        validate_animal(animal)

        if animal in self._animals:
            raise DuplicateAnimalError("Animal already exists in the shelter")

        self._animals.append(animal)

    @log_operation
    def remove_animal(self, animal):
        """Remove animal from the animals list."""

        self._ensure_animal_exists(animal)

        if animal.adopted:
            raise AnimalAlreadyAdoptedError("Cannot remove an adopted animal")

        self._animals.remove(animal)

    @log_operation
    def search_by_name(self, name):
        """Search animal by its name."""

        name = self._normalize_search_query(name)

        result = [
            animal
            for animal in self._animals
            if name in animal.name.strip().casefold()
        ]

        return result

    @log_operation
    def search_by_species(self, species):
        """Search animal by its species."""

        species = self._normalize_search_query(species)

        result = [
            animal
            for animal in self._animals
            if species == animal.species.strip().casefold()
        ]

        return result

    @log_operation
    def adopt_animal(self, animal, adopter):
        """Adopt animal to a specific adopter."""

        self._validate_adopter(adopter)
        self._ensure_animal_exists(animal)

        if animal.adopted:
            raise AnimalAlreadyAdoptedError(f"{animal.name} is already adopted.")

        if not adopter.can_adopt:
            raise MaximumAdoptionReachedError(f"{adopter.name} has reached the adoption limit.")

        adopter._add_animal(animal)
        try:
            animal._assign_adopter(adopter)
        except Exception:
            adopter._remove_animal(animal)
            raise

    @log_operation
    def return_animal(self, animal):
        """Return adopted animal to the shelter."""

        self._ensure_animal_exists(animal)

        if not animal.adopted:
            raise AnimalNotAdoptedError(f"{animal.name} has not been adopted.")

        animal_adopter = animal.adopter

        animal_adopter._remove_animal(animal)
        animal._remove_adopter()

    @property
    def available_animals(self):
        result = tuple(
            animal
            for animal in self._animals
            if not animal.adopted
        )

        return result

    @property
    def adopted_animals(self):
        result = tuple(
            animal
            for animal in self._animals
            if animal.adopted
        )

        return result

    @property
    def animals(self):
        return tuple(self._animals)

    @staticmethod
    def _normalize_search_query(query):
        if not isinstance(query, str):
            raise TypeError("Invalid search query")

        query = query.strip()

        if not query:
            raise InvalidSearchQueryError("You can not enter an empty string")

        query = query.casefold()
        return query

    @staticmethod
    def _validate_adopter(adopter):
        if not isinstance(adopter, Adopter):
            raise TypeError("Invalid adopter type")

    def _ensure_animal_exists(self, animal):
        validate_animal(animal)
        if animal not in self._animals:
            raise AnimalNotFoundError(f"{animal.name} does not exist in the shelter")

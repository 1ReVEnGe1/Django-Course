import unittest
from unittest.mock import patch

from animals import Bird, Cat, Dinosaur, Dog
from exceptions import (
    AnimalAlreadyAdoptedError, AnimalNotAdoptedError, AnimalNotFoundError,
    DuplicateAnimalError, InvalidNationalIDError, InvalidPhoneError,
    InvalidSearchQueryError, MaximumAdoptionReachedError,
)
from people import Adopter
from shelter import Shelter


class ShelterTests(unittest.TestCase):
    def setUp(self):
        self.home = Shelter()
        self.dog = Dog("Rex", 4, "Male", "Husky")
        self.home.add_animal(self.dog)
        self.person = Adopter("Ali", "09120000000", "0012345678")

    def test_search(self):
        cat = Cat("Rexy", 2, "Female", "Siamese")
        self.home.add_animal(cat)
        self.assertEqual(self.home.search_by_name(" REX "), [self.dog, cat])
        self.assertEqual(self.home.search_by_species(" dog "), [self.dog])
        self.assertEqual(self.home.search_by_species("Do"), [])
        with self.assertRaises(InvalidSearchQueryError):
            self.home.search_by_name("  ")

    def test_sounds(self):
        animals = [cls("A", 2, "Male", "Unknown") for cls in (Dog, Cat, Bird, Dinosaur)]
        self.assertEqual(len({animal.make_sound() for animal in animals}), 4)

    def test_duplicate_and_log(self):
        with self.assertLogs("petshelter", "ERROR") as log:
            with self.assertRaises(DuplicateAnimalError):
                self.home.add_animal(self.dog)
        self.assertIn("DuplicateAnimalError", log.output[0])
        self.assertEqual(self.home.animals, (self.dog,))

    def test_remove(self):
        self.home.remove_animal(self.dog)
        self.assertEqual(self.home.animals, ())
        with self.assertRaises(AnimalNotFoundError):
            self.home.remove_animal(self.dog)

    def test_invalid_inputs(self):
        with self.assertRaises(TypeError):
            self.home.add_animal("dog")
        with self.assertRaises(TypeError):
            self.home.adopt_animal(self.dog, None)
        with self.assertRaises(AnimalNotFoundError):
            Shelter().adopt_animal(self.dog, self.person)
        self.assertFalse(self.dog.adopted)

    def test_adopt_return_and_readopt(self):
        self.home.adopt_animal(self.dog, self.person)
        self.assertIs(self.dog.adopter, self.person)
        self.assertEqual(self.home.adopted_animals, (self.dog,))
        other = Adopter("Sara", "09120000001", "0012345679")
        with self.assertRaises(AnimalAlreadyAdoptedError):
            self.home.adopt_animal(self.dog, other)
        with self.assertRaises(AnimalAlreadyAdoptedError):
            self.home.remove_animal(self.dog)
        self.assertEqual(other.adoption_count, 0)
        self.home.return_animal(self.dog)
        self.assertEqual(self.person.adoption_count, 0)
        self.assertIsNone(self.dog.adopter)
        self.assertEqual(self.home.available_animals, (self.dog,))
        with self.assertRaises(AnimalNotAdoptedError):
            self.home.return_animal(self.dog)
        self.home.adopt_animal(self.dog, other)
        self.assertIs(self.dog.adopter, other)

    def test_limit_and_free_slot(self):
        for i in range(9):
            cat = Cat(f"Cat-{i}", 1, "Female", "Siamese")
            self.home.add_animal(cat)
            self.home.adopt_animal(cat, self.person)
        with self.assertRaises(MaximumAdoptionReachedError):
            self.home.adopt_animal(self.dog, self.person)
        self.assertFalse(self.dog.adopted)
        self.home.return_animal(cat)
        self.assertTrue(self.person.can_adopt)
        self.home.adopt_animal(self.dog, self.person)
        self.assertEqual(self.person.adoption_count, 9)

    def test_validation(self):
        with self.assertRaises(InvalidPhoneError):
            Adopter("Ali", "0912aaa23451", "0012345678")
        with self.assertRaises(InvalidNationalIDError):
            Adopter("Ali", "09120000000", "123")
        with self.assertRaises(InvalidPhoneError):
            self.person.phone = "08120000000"
        self.assertEqual(self.person.phone, "09120000000")

    def test_cancelled_assignment(self):
        with patch.object(self.dog, "_assign_adopter", side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.home.adopt_animal(self.dog, self.person)
        self.assertFalse(self.dog.adopted)
        self.assertEqual(self.person.adoption_count, 0)


if __name__ == "__main__":
    unittest.main()

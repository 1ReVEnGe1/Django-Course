from exceptions import AnimalAlreadyAdoptedError, AnimalNotAdoptedError


class Animal:
    def __init__(self, name, age, gender, breed):
        if not isinstance(age, int) or isinstance(age, bool) or age < 0:
            raise ValueError("Age must be a non-negative whole number.")
        if not all(isinstance(v, str) and v.strip() for v in (name, gender, breed)):
            raise ValueError("Name, gender and breed are required.")
        self.name = name.strip()
        self.age = age
        self.gender = gender
        self.breed = breed
        self._adopter = None

    def show_info(self):
        status = "Adopted" if self.adopted else "Available"
        return (
            f"Name: {self.name}\nSpecies: {self.species}\nAge: {self.age}\n"
            f"Gender: {self.gender}\nBreed: {self.breed}\n"
            f"Status: {status}\nSound: {self.make_sound()}"
        )

    def make_sound(self):
        """ return animal sound """
        return '...'

    def _assign_adopter(self, adopter):
        if self.adopted:
            raise AnimalAlreadyAdoptedError("This animal is already adopted.")

        self._adopter = adopter

    def _remove_adopter(self):
        if not self.adopted:
            raise AnimalNotAdoptedError("This animal does not have any adopter")

        self._adopter = None

    @property
    def species(self):
        return type(self).__name__

    @property
    def adopted(self):
        return self.adopter is not None

    @property
    def adopter(self):
        return self._adopter

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r}, age={self.age})"

    def __str__(self):
        return f"{self.name} - {self.species} ({self.age} years old)"


class Dog(Animal):
    def make_sound(self):
        return "hap hap"


class Cat(Animal):
    def make_sound(self):
        return "Meww Meww"


class Bird(Animal):
    def make_sound(self):
        return "Jik Jik"


class Dinosaur(Animal):
    def make_sound(self):
        return "khhh khhhououo"

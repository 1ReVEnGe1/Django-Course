from animals import Animal

def validate_animal(animal):
    """ Check if entered animal type is inherited from Animal class """
    if not isinstance(animal, Animal):
        raise TypeError("Invalid animal") 
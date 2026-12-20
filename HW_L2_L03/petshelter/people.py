from validators import validate_animal
from animals import Dog

class Adopter:
    MAX_ADOPTED_ANIMALS = 9
    
    def __init__(self, name, phone, national_id):
        self.name = name
        self.phone = phone
        self.national_id = national_id
        self._adopted_animals = []
        
    def _add_animal(self, animal):
        validate_animal(animal)
        
        if animal in self._adopted_animals:
            raise ValueError("Animal is already registered with this adopter.")
        
        if not self.can_adopt:
            raise ValueError(f"Maximum adoption limit of  {self.MAX_ADOPTED_ANIMALS} animals reached.")
        
        self._adopted_animals.append(animal)
    
    def _remove_animal(self, animal):
        validate_animal(animal)
        
        if animal not in self._adopted_animals:
            raise ValueError(f"{animal} is not registered with this adopter.")
        
        self._adopted_animals.remove(animal)
        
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
    
    
if __name__ == "__main__":
    person1 = Adopter("Amirreza Nouri", '09386703273', '1630305316')
    
    dogs = [
        Dog(f"Dog-{i}", 3, "male", "Husky")
        for i in range(1, 11)
    ]
    
    for i, dog in enumerate(dogs, 1):
        try:
            person1._add_animal(dog)
        except (ValueError, TypeError) as error:
            print(error)
        else:
            print(f"{dog.name} added successfully")
            
    print(person1.adoption_count)
    print(person1.can_adopt)
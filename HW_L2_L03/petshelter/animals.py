from exceptions import (
    AnimalAlreadyAdoptedError,
    AnimalNotAdoptedError
    )

class Animal:
    def __init__(self, name, age, gender, breed):
        self.name = name
        self.age = age
        self.gender = gender
        self.breed = breed
        self._adopter = None
        
    def show_info(self):
        """ Show animal information """
        result = f"""
        ------------------------
        Animal Information
        -------------------------
        Name: {self.name.title()} 
        Species: {self.species} 
        Age: {self.age} 
        Gender: {self.gender.title()} 
        Breed: {self.breed} 
        Status: {"Adopted" if self.adopted else "Not Adopted"} 
        Sound: {self.make_sound()} 
        -------------------------
        """
        return result
    
    def make_sound(self):
        """ return animal sound """
        return '...'
    
    def _assign_adopter(self, adopter):
        if self.adopted:
            raise AnimalAlreadyAdoptedError("This animal already adopted")
        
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
        return f"{type(self).__name__}(name = {self.name!r}, age={self.age})"
    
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
    

if __name__ == "__main__":
    dog1 = Dog("Rex", 12, "male", "German Shepherd")

    print(dog1.adopter)
    print(dog1.adopted)
    print(type(dog1.adopted))
    print(dog1.species)
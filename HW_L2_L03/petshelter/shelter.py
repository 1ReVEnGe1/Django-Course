from animals import Animal, Dog, Cat
from validators import validate_animal

class Shelter:
    def __init__(self):
        self._animals = []
            
    def add_animal(self, animal):
        """ Add animal to the animals list """

        self.validate_animal(animal)
          
        if animal in self._animals:
            raise ValueError("Animal already exists in the shelter")
        
        self._animals.append(animal)
    
    def remove_animal(self, animal):
        """ Remove animal from the animals list """        

        self.validate_animal(animal)
        
        if animal not in self._animals:
            raise ValueError("Animal does not exist in the shelter")
        
        if animal.adopted:
            raise ValueError("Cannot remove an adopted animal")
        
        self._animals.remove(animal)
    
    def search_by_name(self, name):
        """ Search animal by its name """
            
        name = self._normalize_search_query(name)
        
        result = [
            animal 
            for animal in self._animals 
            if name in animal.name.strip().casefold() 
        ]
        
        return result
    
    def search_by_species(self, species):
        """ Search animal by its species """
        
        species = self._normalize_search_query(species)

        result = [
            animal
            for animal in self._animals
            if species == animal.species.strip().casefold()
        ]
        
        return result
    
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
        """ Check if searched query is string and does not have extra spaces """
        if not isinstance(query, str):
            raise TypeError("Invalid search query")
        
        query = query.strip()
                       
        if not query:
            raise ValueError("You can not enter an empty string")
        
        query = query.casefold()
        return query 
    

if __name__ == "__main__":
    shelter1 = Shelter()            
    dog1 = Dog("Rex", 12, "male", "German Shepherd")
    dog2 = Dog("Rex", 5, "male", "Husky")
    cat1 = Cat("Moka", 4, "female", "Siamese")
    cat2 = Cat("Luna", 3, "female", "Persian")

    shelter1.add_animal(dog1)
    shelter1.add_animal(dog2)
    shelter1.add_animal(cat1)
    shelter1.add_animal(cat2)
    
    cat2.adopted = True

    # print(shelter1.search_by_name('rex  ')) 
    # print(shelter1.search_by_species('BIRD  ')) 
    print(shelter1.available_animals)
    print(shelter1.adopted_animals)
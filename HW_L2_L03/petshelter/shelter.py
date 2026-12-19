from animals import Animal, Dog, Cat


class Shelter:
    def __init__(self):
        self.animals = []
        
    def add_animal(self, animal):
        """ Add animal to the animals_list """
        
        
        if not isinstance(animal, Animal):
            raise TypeError("Invalid animal")
          
        if animal in self.animals:
            raise ValueError("This animal already added")
        
        self.animals.append(animal)
           
                        
shelter1 = Shelter()            
dog1 = Dog('rex', 12, 'male', 'German Shepherd')    
cat1 = Cat('moka', 4, 'female', 'Siamese')


animals = [
    dog1,
    cat1,
    dog1,
    True,
    1234,
    "Hello"
]           

for animal in animals:
    try:
        shelter1.add_animal(animal)  
              
    except TypeError as error:
        print(error)
        
    except ValueError as error:
        print(error)
        
    else:
        print(f"{animal.name.title()} added successfully")


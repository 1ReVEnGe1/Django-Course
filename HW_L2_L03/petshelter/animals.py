class Animal:
    def __init__(self, name, age, gender, breed):
        self.name = name
        self.age = age
        self.gender = gender
        self.breed = breed
        self.adopted = False
        
    def show_info(self):
        """ Show animal information """
        result = f"""
        ------------------------
        Animal Information
        -------------------------
        Name: {self.name.title()} 
        Species: {type(self).__name__} 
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
    

dog1 = Dog('rex', 12, 'male', 'German Shepherd')
cat1 = Cat('moka', 4, 'female', 'Siamese')
bird1 = Bird('jik', 2, 'female', 'Persian')
dinosaur1 = Dinosaur('tirex', 2, 'male', 'tirex-type')


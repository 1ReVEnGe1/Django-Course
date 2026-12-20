class PetShelterError(Exception):
    pass



class AnimalError(PetShelterError):
    pass

class AnimalNotFoundError(AnimalError):
    pass

class DuplicateAnimalError(AnimalError):
    pass



class AdoptionError(PetShelterError):
    pass

class AnimalAlreadyAdoptedError(AdoptionError):
    pass

class AnimalNotAdoptedError(AdoptionError):
    pass

class MaximumAdoptionReachedError(AdoptionError):
    pass



class ValidationError(PetShelterError):
    pass

class InvalidPhoneError(ValidationError):
    pass

class InvalidNationalIDError(ValidationError):
    pass

class InvalidSearchQueryError(ValidationError):
    pass


if __name__ == "__main__":
    error = AnimalNotFoundError("Animal not found")
    
    print(isinstance(error, AnimalNotFoundError))
    print(isinstance(error, AnimalError))
    print(isinstance(error, PetShelterError))
    print(isinstance(error, Exception))
    print(isinstance(error, AdoptionError))
    
    print(error)
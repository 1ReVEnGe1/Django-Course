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

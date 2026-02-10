class Animal:
    """
    represents a simple Animal with attributes species and age
    """
    def __init__(self, species : str = "default species", age : int = 0) -> None:
        """
        :param self: refers to the initializing object
        :param species: a string representation of the Animal object's species attribute
        :type species: str
        :param age: an int representation of the Animal object's age attribute
        :type age: int
        """
        self._species = species
        self._age = age
    
    def __str__(self) -> str:
        """
        :param self: refers to the initializing object
        :return: a string representation of the Animal object
        :rtype: str
        """
        str_rep = f"a {self._age}-year-old {self._species}"
        return str_rep
    
    def get_species(self) -> str:
        """
        :param self: refers to the initializing object
        :return: the Animal object's species attribute
        :rtype: str
        """
        return self._species
    
    def set_species(self, new_species : str) -> None:
        """
        :param self: refers to the initializing object
        :param new_species: a string representation of what we want the Animal object's species to become
        :type new_species: str
        """
        self._species = new_species

    def get_age(self) -> int:
        """
        :param self: refers to the initializing object
        :return: the Animal object's self attribute
        :rtype: int
        """
        return self._age
    
    def set_age(self, new_age : int) -> None:
        """
        :param self: refers to the initializing object
        :param new_age: an int representation of what we want the Animal object's age to become
        :type new_age: int
        """
        self._age = new_age

class Pet(Animal): # Pet is-a Animal (Pet inherits from Animal)
    """
    Docstring for Pet
    """
    def __init__(self, species : str, age : int, name : str = "Default Name") -> None:
        """
        :param self: refers to the initializing object
        :param species: Description
        :type species: str
        :param age: Description
        :type age: int
        :param name: Description
        :type name: str
        """
        super().__init__(species, age)
        self._name = name

    def __str__(self) -> str:
        """
        :param self: refers to the initializing object
        :return: Description
        :rtype: str
        """
        base = super().__str__() # take advantage of Animal's __str__
        str_rep = f"{base} named {self._name}" 
        return str_rep
    
    def get_name(self) -> str:
        """
        :param self: refers to the initializing object
        :return: the Pet object's name attribute
        :rtype: str
        """
        return self._name
    
    def set_name(self, new_name : str) -> None:
        """
        :param self: refers to the initializing object
        :param new_name: a string representation of what we want the Pet object's name to become
        :type new_name: str
        """
        self._name = new_name

class WildAnimal(Animal): # WildAnimal is-a Animal (WildAnimal inherits from Animal)
    """
    Creates a simple WildAnimal object
    """
    def __init__(self, species : str, age : int, noise : str = "rawr") -> None:
        """
        :param self: refers to the initializing object
        :param species: Description
        :type species: str
        :param age: Description
        :type age: int
        :param noise: Description
        :type noise: str
        """
        super().__init__(species, age)
        self._ferocious_noise = noise
    
    def __str__(self) -> str:
        """
        :param self: refers to the initializing object
        :return: Description
        :rtype: str
        """
        base = super().__str__() # take advantage of Animal's __str__
        str_rep = f"{base} that goes {self._ferocious_noise}"
        return str_rep
    
    def get_ferocious_noise(self) -> str:
        """
        :param self: refers to the initializing object
        :return: returns the WildAnimal object's _ferocious_noise attribute
        :rtype: str
        """
        return self._ferocious_noise

    def set_ferocious_noise(self, new_noise) -> None:
        """
        :param self: refers to the initializing object
        :param new_noise: a string representation of what we want the WildAnimal object's ferocious_noise to become
        """
        self._ferocious_noise = new_noise

def main():
    callie = Pet("dog", 1, "Callie")
    a1 = Animal()
    a2 = Animal("giraffe", 7)
    wa1 = WildAnimal("tiger", 4, "RAAAWR")
    all_animals = [callie, a1, a2, wa1] # list of Animal references
    for animal in all_animals:
        print(animal)

main()
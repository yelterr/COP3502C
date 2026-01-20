from pakuri import Pakuri

class Pakudex:
    def __init__(self, capacity=20):
        self.capacity = capacity
        self.critters = []

    # Returns the size of the critters array
    def get_size(self):
        return len(self.critters)

    # Returns the max capacity
    def get_capacity(self):
        return self.capacity

    # Returns the array of critters
    def get_species_array(self):
        if len(self.critters) == 0:
            return None
        else:
            species_str_array = []
            for critter in self.critters:
                species_str_array.append(critter.get_species())
            return species_str_array

    # Returns the attack, defense, and speed of the inputted species
    def get_stats(self, species):
        correct_critter = None
        for i, critter in enumerate(self.critters):
            if critter.get_species() == species:
                correct_critter = critter
                break

        # If no critter was found with that species, return None
        if correct_critter == None:
            return None

        attack = correct_critter.get_attack()
        defense = correct_critter.get_defense()
        speed = correct_critter.get_speed()

        return [attack, defense, speed]

    # Sorts the pakuri in the critters list based on species name
    def sort_pakuri(self):
        self.critters = sorted(self.critters, key=(lambda x : x.get_species()))

    # Adds a pakuri to critters list unless capacity has been reached or if the critter is already in the list
    def add_pakuri(self, species):
        amt_critters = len(self.critters)

        # Tests if full capacity has been reached
        if amt_critters >= self.capacity:
            return False

        # Tests for duplicates
        for critter in self.critters:
            if critter.get_species() == species:
                return False

        self.critters.append(Pakuri(species))
        return True

    # Evolves a species of critter in the list of critters
    def evolve_species(self, species):
        for critter in self.critters:
            if critter.get_species() == species:
                critter.evolve()
                return True

        return False
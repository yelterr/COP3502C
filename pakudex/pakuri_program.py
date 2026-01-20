from pakudex import Pakudex

# Loops the capacity input prompt until a valid capacity is entered
def get_capacity():
    while True:
        try:
            capacity = int(input("Enter max capacity of the Pakudex: "))

            # Makes sure the capacity is a positive int
            if capacity <= 0:
                raise ValueError

            return capacity
        except:
            print("Please enter a valid size.")

# This function prints the menu and loops the input prompt until a valid input is entered
def get_menu_choice():
    while True:
        print("\nPakudex Main Menu")
        print("-----------------")
        print("1. List Pakuri")
        print("2. Show Pakuri")
        print("3. Add Pakuri")
        print("4. Evolve Pakuri")
        print("5. Sort Pakuri")
        print("6. Exit\n")
        try:
            choice = int(input("What would you like to do? "))

            # Makes sure the menu choice is a positive int and between 1 and 6
            if choice <= 0 or not (choice <= 6):
                raise ValueError

            return choice
        except:
            print("Unrecognized menu selection!")

def main():
    print("Welcome to Pakudex: Tracker Extraordinaire!")
    capacity = get_capacity()
    print(f"The Pakudex can hold {capacity} species of Pakuri.")
    pakudex = Pakudex(capacity)

    while True:
        menu_choice = get_menu_choice()

        # List Pakuri
        if menu_choice == 1:
            pakuri_list = pakudex.get_species_array()
            if pakuri_list != None:
                print("Pakuri In Pakudex:")
                for i, pakuri in enumerate(pakuri_list):
                    print(f"{i+1}. {pakuri}")
            else:
                print("No Pakuri in Pakudex yet!")

        # Show Pakuri
        elif menu_choice == 2:
            species = input("Enter the name of the species to display: ")
            stats = pakudex.get_stats(species)
            if stats != None:
                print(f"Species: {species}")
                print(f"Attack: {stats[0]}")
                print(f"Defense: {stats[1]}")
                print(f"Speed: {stats[2]}")
            else:
                print("Error: No such Pakuri!")

        # Add Pakuri
        elif menu_choice == 3:
            # First checks to see if capacity has been reached
            if pakudex.get_size() == pakudex.get_capacity():
                print("Error: Pakudex is full!")

            # If capacity hasn't been reached, then we try to add the Pakuri to the Pakudex
            else:
                species = input("Enter the name of the species to add: ")
                result = pakudex.add_pakuri(species)
                if result:
                    print(f"Pakuri species {species} successfully added!")
                else:
                    print("Error: Pakudex already contains this species!")

        # Evolve Pakuri
        elif menu_choice == 4:
            species = input("Enter the name of the species to evolve: ")
            result = pakudex.evolve_species(species)
            if result:
                print(f"{species} has evolved!")
            else:
                print("Error: No such Pakuri!")

        # Sort Pakuri
        elif menu_choice == 5:
            pakudex.sort_pakuri()
            print("Pakuri have been sorted!")

        # Exit
        elif menu_choice == 6:
            print("Thanks for using Pakudex! Bye!")
            break



if __name__ == "__main__":
    main()
import sys
from heifer_generator import HeiferGenerator

def list_cows(cows, type):
    print(f"{type} available: ", end="")
    for cow in cows:
        print(cow.name, end=" ")

def find_cow(name, cows):
    for cow in cows:
        if name == cow.name:
            return cow
    return None

def main():
    cmd_args = sys.argv[1:]
    cows = HeiferGenerator.get_cows()
    file_cows = HeiferGenerator.get_file_cows()

    # For the "-l" argument
    if cmd_args[0] == "-l":
        list_cows(cows, "Cows")
        print()
        list_cows(file_cows, "File cows")

    # To discern the name and message in the args when -n is present
    elif cmd_args[0] == "-n":
        name = cmd_args[1]
        message = cmd_args[2:]
        cow = find_cow(name, cows)

        # Test for dragon, and then print dragon message
        try:
            if cow.can_breathe_fire():
                print(" ".join(message))
                print(cow.image)
                print("This dragon can breathe fire.")
            else:
                print(" ".join(message))
                print(cow.image)
                print("This dragon cannot breathe fire.")
            dragon = True
        except:
            dragon = False

        if cow == None:
            print(f"Could not find {name} cow!")
        elif dragon == False:
            print(" ".join(message))
            print(cow.image)

    # Discern the file_cow name and message
    elif cmd_args[0] == "-f":
        name = cmd_args[1]
        message = cmd_args[2:]
        file_cow = find_cow(name, file_cows)
        if file_cow:
            print(" ".join(message))
            with open(file_cow.filename) as image:
                image = image.read()
                print(image)
        else:
            print(f"Could not find {name} cow!")

    # If no -n or -l in the beginning, then all args are message
    else:
        print(" ".join(cmd_args))
        print(cows[0].image)


if __name__ == "__main__":
    main()
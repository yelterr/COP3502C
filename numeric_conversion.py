# Gets the user's choice.
def get_choice():
    print("Decoding Menu")
    print("-------------")
    print("1. Decode hexadecimal")
    print("2. Decode binary")
    print("3. Convert binary to hexadecimal")
    print("4. Quit\n")

    choice = int(input("Please enter an option: "))
    return choice

# Converts one character of hex into base10
def hex_char_decode(digit):
    digit = digit.lower()
    hex_values = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
               '7': 7, '8': 8, '9': 9, 'a': 10, 'b': 11, 'c': 12, 'd': 13,
               'e': 14, 'f': 15}

    return hex_values[digit]

# Converts an entire string into hex.
def hex_string_decode(hex):
    hex = hex.lower()
    hex = hex.replace("0x", "")
    base10 = 0
    for digit in hex:
        base10 = (base10 * 16) + hex_char_decode(digit)

    return base10

# Converts binary to base 10
def binary_string_decode(binary):
    binary = binary.replace("0b", "")
    base10 = 0
    for i, digit in enumerate(reversed(binary)):
        digit = int(digit)
        base10 += digit * 2 ** i
    return base10

# My own version of hex()
# Converts base10 to hex
def convert_to_hex(base10):
    hex = ""
    hex_characters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"]

    while base10 > 0:
        rem = base10 % 16
        hex += hex_characters[rem]
        base10 = base10 // 16

    return hex[::-1]

# Converts binary to hex
def binary_to_hex(binary):
    return convert_to_hex(binary_string_decode(binary))

# This is in a function so that the unit-tests work.
def numeric_conversion():
    # Loops until the user chooses to exit
    while True:
        choice = get_choice()

        if choice == 1:
            hex = input("Please enter the numeric string to convert: ")
            print("Result:", hex_string_decode(hex), "\n")
        elif choice == 2:
            binary = input("Please enter the numeric string to convert: ")
            print("Result:", binary_string_decode(binary), "\n")
        elif choice == 3:
            binary = input("Please enter the numeric string to convert: ")
            print("Result:", binary_to_hex(binary), "\n")
        elif choice == 4:
            break

    print("Goodbye!")

# Without this, the unit tests don't work.
if __name__ == "__main__":
    numeric_conversion()
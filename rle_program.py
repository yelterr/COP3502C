import console_gfx

# Creates a console_gfx object
ConsoleGfx = console_gfx.ConsoleGfx

# Gets the user's menu choice whenever needed.
def get_choice():
    print("\nRLE Menu")
    print("--------")
    print("0. Exit")
    print("1. Load File")
    print("2. Load Test Image")
    print("3. Read RLE String")
    print("4. Read RLE Hex String")
    print("5. Read Data Hex String")
    print("6. Display Image")
    print("7. Display RLE String")
    print("8. Display Hex RLE Data")
    print("9. Display Hex Flat Data\n")

    # Loops until the user inputs a valid choice
    while True:
        try:
            choice = int(input("Select a Menu Option: "))
            if not(0 <= choice <= 9):
                print("Error! Invalid input.")
                continue
            else:
                return choice
        except:
            print("Error! Invalid input.")

# Converts a base 10 number to Hex
def base_ten_char_to_hex(base10):
    hex_values = {0:"0", 1:"1", 2:"2", 3:"3", 4:"4", 5:"5",
                  6: "6",7:"7", 8:"8", 9:"9", 10:"a", 11:"b",
                  12: "c",13:"d", 14:"e", 15:"f"}

    return hex_values[base10]

# Decodes a single digit of hex
def hex_char_decode(digit):
    digit = digit.lower()
    hex_values = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
               '7': 7, '8': 8, '9': 9, 'a': 10, 'b': 11, 'c': 12, 'd': 13,
               'e': 14, 'f': 15}

    return hex_values[digit]

# Converts a list to hex
# Ex: to_hex_string([3, 15, 6, 4]) yields string "3f64"
def to_hex_string(data):
    hex = ""
    for num in data:
        hex += base_ten_char_to_hex(num)
    return hex

# Returns encoding in RLE of the raw data passed in
# Ex: encode_rle([15, 15, 15, 4, 4, 4, 4, 4, 4]) yields list [3, 15, 6, 4]
def encode_rle(flat_data):
    # Translate every singe piece of flat_data into base10 just in case of a specific test case.
    for i, item in enumerate(flat_data):
        if type(item) != int:
            flat_data[i] = hex_char_decode(item)
    counts = []
    nums = []
    for i in flat_data:
        if i not in nums:
            nums.append(i)
            counts.append(1)
        else:
            if nums[-1] == i:
                if counts[-1] == 15:
                    counts.append(1)
                    nums.append(i)
                else:
                    counts[-1] += 1
            else:
                counts.append(1)
                nums.append(i)

    encoded = []
    for i in range(len(nums)):
        encoded.append(counts[i])
        encoded.append(nums[i])

    return encoded

# Gets the length of decompressed RLE data
# Ex: get_decoded_length([3, 15, 6, 4]) yields integer 9
def get_decoded_length(rle_data):
    length = 0
    for i in range(len(rle_data)):
        if not i % 2:
            length += rle_data[i]
        else:
            continue

    return length

# Returns decoded RLE data
# Ex: decode_rle([3, 15, 6, 4]) yields list [15, 15, 15, 4, 4, 4, 4, 4, 4]
def decode_rle(rle_data):
    counts = []
    nums = []
    for i in range(len(rle_data)):
        if not i % 2:
            counts.append(rle_data[i])
        else:
            nums.append(rle_data[i])

    decoded = []

    for j, count in enumerate(counts):
        for _ in range(count):
            decoded.append(nums[j])

    return decoded

# Turns a hex string into byte data
# Ex: string_to_data ("3f64") yields list [3, 15, 6, 4]
def string_to_data(data_string):
    split_string = list(data_string)
    data = []
    for char in split_string:
        data.append(hex_char_decode(char))

    return data

# Counts number of runs of data in an image data set
# Ex: count_runs([15, 15, 15, 4, 4, 4, 4, 4, 4]) yields integer 2
def count_runs(flat_data):
    hex = encode_rle(flat_data)
    return int(len(hex)/2)

# Translates RLE data into something a human can read
# Ex: to_rle_string([15, 15, 6, 4]) yields string "15f:64"
def to_rle_string(rle_data):
    rle_string = ""
    for i, item in enumerate(rle_data):
        # If the item is a run length
        if not(i % 2):
            rle_string += str(item)
        else:
            rle_string += str(base_ten_char_to_hex(item))
            rle_string += ":"

    # Since this loop should always end the string with a colon, I remove it.
    return rle_string[:-1]

# Translates a string into RLE byte data
# Ex: string_to_rle("15f:64") yields list [15, 15, 6, 4]
def string_to_rle(rle_string):
    rle_list = rle_string.split(":")

    rle_data = []
    for run in rle_list:
        length = run[:-1]
        digit = run[-1]
        rle_data.append(int(length))
        rle_data.append(hex_char_decode(digit))

    return rle_data

# Runs the program
def main():
    # Pre-menu text
    print("Welcome to the RLE image encoder!")
    print("\nDisplaying Spectrum Image:")
    ConsoleGfx.display_image(ConsoleGfx.test_rainbow)
    print()
    # Saves the file to be used later
    file = 0
    #to_decode = 0
    # Loops so the user can continue using the program until they exit.
    while True:
        #print(file)
        choice = get_choice()

        # Exit
        if choice == 0:
            break

        # Load File
        elif choice == 1:
            file = input("Enter name of file to load: ")
            file = ConsoleGfx.load_file(file)

        # Load Test Image
        elif choice == 2:
            file = ConsoleGfx.test_image
            print("Test image data loaded.")

        # Read RLE String
        elif choice == 3:
            rle_string = input("Enter an RLE string to be decoded: ")
            file = string_to_rle(rle_string)

        # Read RLE Hex String
        elif choice == 4:
            hex_string = input("Enter the hex string holding RLE data:")
            file = string_to_data(hex_string)

        # Read Data Hex String
        elif choice == 5:
            flat_hex_string = input("Enter the hex string holding flat data: ")
            file = encode_rle(list(flat_hex_string))

        # Display Image
        elif choice == 6:
            #print(file)
            print("Displaying image...")
            ConsoleGfx.display_image(file)

        # Display RLE String
        elif choice == 7:
            if file:
                print("RLE representation:", to_rle_string(file))
            else:
                print("RLE representation: (no data)")

        # Display Hex RLE Data
        elif choice == 8:
            if file:
                print("RLE hex values:", to_hex_string(file))
            else:
                print("RLE hex values: (no data)")

        # Display Hex Flat Data
        elif choice == 9:
            if file:
                flat_hex_list = decode_rle(file)
                flat_hex_list = [base_ten_char_to_hex(i) for i in flat_hex_list]
                print("Flat hex values:", "".join(flat_hex_list))
            else:
                print("Flat hex values: (no data)")

if __name__ == "__main__":
    main()
    #test = "3f64"
    #print(string_to_data(test))
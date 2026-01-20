while True: # This while loop gets the input from the user
    try: # The try and except makes sure the program doesn't break if the user doesn't input a number
        int1 = float(input("Enter first operand: "))
        int2 = float(input("Enter second operand: "))
        break # breaks out of the loop when the program successfully gets 2 numbers
    except:
        print("Please enter a number.")
        continue # Continues the loop when the program doesn't get any numbers.

print("\nCalculator Menu") # Menu
print("---------------")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

while True: # This loop gets the operation
    try: # If the user doesn't input
        choice = int(input("Which operation do you want to perform? "))
        break
    except:
        print("Please choose 1-4.")

if choice == 1: # These if statements go through the operation options, do the operations, and print the outcome. The else is for any invalid ints.
    result = str(int1 + int2)
    print("The result of the operation is " + result + ". Goodbye!")
elif choice == 2:
    result = str(int1 - int2)
    print("The result of the operation is " + result + ". Goodbye!")
elif choice == 3:
    result = str(int1 * int2)
    print("The result of the operation is " + result + ". Goodbye!")
elif choice == 4:
    result = str(int1 / int2)
    print("The result of the operation is " + result + ". Goodbye!")
else:
    print("Error: Invalid selection! Terminating program.")
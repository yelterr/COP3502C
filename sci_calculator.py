import math

def print_menu(result): # Function to print menu so that later on the while loop looks nicer
    print("Current Result:", result)
    print("\nCalculator Menu")
    print("---------------")
    print("0. Exit Program")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Logarithm")
    print("7. Display Average\n")

def do_math(num1, num2, choice): # Takes in the 2 operands, the choice, and then returns the result
    if choice == 1:
        return num1 + num2
    elif choice == 2:
        return num1 - num2
    elif choice == 3:
        return num1 * num2
    elif choice == 4:
        return num1 / num2
    elif choice == 5:
        return num1 ** num2
    elif choice == 6:
        return math.log(num2, num1)
    elif choice == 7:
        return "no"

def get_operands(text): # Allows for the user to input 'result' if they want to use the past result in their operations.
    while True:
        user_input = input(text)
        try:
            user_input = float(user_input)
            return user_input
        except:
            if user_input.lower() == "result":
                return result
            else:
                print("Please input either a valid float or 'result'.")
                continue

choice = "EMPTY" # Placeholder so that my loop starts
result = 0.0 # Placeholder so that print_menu() func can run
sum_of_calc = 0.0
num_of_calc = 0
while choice: # Equivalent to while choice != 0, keeps running the loop until choice is 0
    print_menu(result)
    while True: # This while loop exists so that everything else can run without printing the menu again.
        while True: # This while loop is so that until there is a valid menu selection, keep prompting the user
            try:
                choice = int(input("Enter Menu Selection: "))
                if 0 <= choice <= 7:
                    break
                else:
                    raise ValueError
            except:
                print("\nError: Invalid selection!\n")
                continue

        if not(choice): # If choice is 0, stop the program here
            break
        elif choice == 7: # If the choice is 7, print the sum of calculations, the number of calculations, then the average of all calculations
            if num_of_calc != 0:
                print("\nSum of calculations:", sum_of_calc)
                print("Number of calculations:", num_of_calc)
                print("Average of calculations:", round(sum_of_calc / num_of_calc, 2), "\n")
                continue
            else: # If the number of calculations is 0, print the error and prompt the user for menu selection again.
                print("Error: No calculations yet to average!")
                continue

        first_operand = get_operands("Enter first operand: ") # Gets first operand
        second_operand = get_operands("Enter second operand: ") # Gets second operand


        result = do_math(first_operand, second_operand, choice) # Stores output in the result variable so we have it for next loop
        sum_of_calc += result # Keeps track of the sums of all calculations
        num_of_calc += 1 # Keeps track of number of calculations
        break # I break so that it prints the menu again

print("\nThanks for using this calculator. Goodbye!") # Whenever the big loop ends, it says thanks to the user for using the calculator.




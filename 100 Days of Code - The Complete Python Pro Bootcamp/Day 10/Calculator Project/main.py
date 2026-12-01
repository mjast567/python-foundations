import art
def add(n1, n2):
    return n1 + n2
# TODO: Write out other 3 functions subtract multiply divide
def divide(n1, n2):
    return n1 / n2
def multiply(n1, n2):
    return n1 * n2
def subtract(n1, n2):
    return n1 - n2
# TODO: add these 4functions into a dictionary as the values
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
# TODO: use the dictionary operations to perform calculations. Multiply 4 by 8 using the dictionary
def calculator():
    print(operations["+"](4, 8))
    print(art.logo)
    calculator_on=True
    exit=""
    previous_result=0
    while calculator_on==True:
        result=0
        if previous_result == 0:
            number_1 = float(input("Enter the first number: "))
        else:
            number_1=previous_result
        number_2 = float(input("Enter the second number: "))
        operation = input("+\n-\n*\n/\nEnter the operation: ")
        while operation not in ["+", "-", "*","/"]:
            print("Invalid operation")
            operation = input("+\n-\n*\n/\nEnter the operation: ")
        calculation = operations[operation](number_1, number_2)
        print(f"The result of {number_1} {operation} {number_2} = {calculation}")
        keep_number = input("\nDo you want to continue with a previous number(y/n) or exit (x)?: ")
        if keep_number == "y":
            previous_result = calculation
        elif keep_number == "n":
            previous_result = 0
        elif keep_number == "x":
            calculator_on = False
        else:
            while keep_number not in ["y", "n"]:
                print("Invalid operation")
                keep_number = input("\nDo you want to continue with a previous number(y/n)?: ")
calculator()
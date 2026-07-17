import art
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
def calculator():
    print(art.logo)
    f_number = float(input("Enter the first number?: "))
    continue_calculation = True
    while continue_calculation:
        for symbol in operations:
            print(symbol)
        operator = input("Pick an operation")
        l_number= float(input("Enter the next number?: "))

        solution = operations[operator](f_number,l_number)
        print(f"{f_number} {operator} {l_number} = {solution}")

        continue_with_operation = input(f"Type 'y' to continue calculating with {solution} or type 'n' to start a new calculation: ").lower()

        if continue_with_operation == 'y':
            f_number = solution
        else:
            continue_calculation = False
            print("\n" * 50)
            calculator()
calculator()


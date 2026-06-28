# All comments will be made by Ibrahim Omer and not AI

def add(x, y):
    return x + y              # def add(x, y): is making a function

def subtract(x, y):
    return x - y

def multiply(x, y):            # Lines 3-15 are all making functions
    return x * y               # This streamlines the code and makes it much smaller and feasible

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def calculator():
    print("--- Simple Python Calculator ---")    # Title Print
    
    while True:       # Loops infinitely instead of doing 1 calculation and stopping.
        print("1. Add (+)")
        print("2. Subtract (-)")               # Pick a function
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Exit")      # Exit option
        
        choice = input("Enter choice (1-5): ")              # 
        
        if choice == '5':
            print("Goodbye!")
            break
            
        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))     # Float turns number in decimal
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")        # Prevents non numbers from being entered
                continue
             
            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")     # Addition
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}") # Subtraction
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}") # Multiplication
            elif choice == '4':
                print(f"Result: {num1} / {num2} = {divide(num1, num2)}")   # Division
        else:
            print("Invalid choice. Please select a valid option.")

# Run the calculator
if __name__ == "__main__":
    calculator()
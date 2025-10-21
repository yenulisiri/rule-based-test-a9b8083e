class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return None
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        print(f"Clearing calculator. Previous result was {self.result}.")
        self.result = 0.0
        print("Calculator cleared. Result is now 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, calculator : uses=None):
        self.calculator = calculator
        self.calculator : uses = calculator : uses
    def __init__(self):
        def __init__(self):
            self.calculator = Calculator()
            print("CalculatorUI initialized and ready.")
    def start(self) -> None:
            def getResult(self) -> float: return 0.0
        def start(self) -> None:
            print("Welcome to the Python Calculator!")
            while True:
                self.showMenu()
                choice = input("Enter your choice (1-6): ").strip()
                if choice == '1':
                    self.performCalculation("add")
                elif choice == '2':
                    self.performCalculation("subtract")
                elif choice == '3':
                    self.performCalculation("multiply")
                elif choice == '4':
                    self.performCalculation("divide")
                elif choice == '5':
                    self.calculator.clear()
                    print(f"Current stored result: {self.calculator.getResult()}")
                elif choice == '6':
                    print("Exiting Calculator. Goodbye!")
                    sys.exit(0) # Terminate the application gracefully
                else:
                    print("Invalid choice. Please select an option from 1 to 6.")
                print("-" * 40) # Separator for clear output
    def showMenu(self) -> None:
        def showMenu(self) -> None:
            print("\\n--- Calculator Menu ---")
            print("1. Add two numbers")
            print("2. Subtract two numbers")
            print("3. Multiply two numbers")
            print("4. Divide two numbers")
            print("5. Clear current result")
            print("6. Exit application")
            print(f"Current Result: {self.calculator.getResult():.2f}") # Display with 2 decimal places
            print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                num_str = input(prompt).strip()
                return float(num_str)
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
            def subtract(self, a: float, b: float) -> float: return 0.0
            def multiply(self, a: float, b: float) -> float: return 0.0
            def divide(self, a: float, b: float) -> float | None: return 0.0
            def getResult(self) -> float: return 0.0
        def performCalculation(self, operation_name: str) -> None:
            print(f"--- Performing {operation_name.capitalize()} Operation ---")
            num1 = self.getNumberInput("Enter the first number: ")
            if num1 is None:
                print("First number input cancelled or invalid, returning to menu.")
                return
            num2 = self.getNumberInput("Enter the second number: ")
            if num2 is None:
                print("Second number input cancelled or invalid, returning to menu.")
                return
            result = None
            expression = ""
            if operation_name == "add":
                result = self.calculator.add(num1, num2)
                expression = f"{num1} + {num2}"
            elif operation_name == "subtract":
                result = self.calculator.subtract(num1, num2)
                expression = f"{num1} - {num2}"
            elif operation_name == "multiply":
                result = self.calculator.multiply(num1, num2)
                expression = f"{num1} * {num2}"
            elif operation_name == "divide":
                result = self.calculator.divide(num1, num2)
                expression = f"{num1} / {num2}"
            else:
                print(f"Application Error: Unknown operation '{operation_name}' requested.")
                return
            if result is not None:
                print(f"Calculation Result: {expression} = {result:.2f}")
                print(f"Calculator's current stored result: {self.calculator.getResult():.2f}")
            else:
                print(f"Operation '{operation_name}' failed.")
            print("Operation complete. Returning to main menu.")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()


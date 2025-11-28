class Calculator:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation.lower()

    def calculate(self):
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "subtract":
            return self.a - self.b
        elif self.operation == "multiply":
            return self.a * self.b
        elif self.operation == "divide":
            if self.b == 0:
                raise ValueError("Cannot divide by zero!")
            return self.a / self.b
        else:
            raise ValueError("Invalid operation type!")


# Example Usage:
a = float(input("Enter a: "))
b = float(input("Enter b: "))
op = input("Enter operation (add, subtract, multiply, divide): ")

calc = Calculator(a, b, op)

try:
    print("Result:", calc.calculate())
except Exception as e:
    print("Error:", e)

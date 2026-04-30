class ExpressionSolver:
    def __init__(self, expression):
        """Initialize with a string expression."""
        self.expression = expression
        self.result = None

    def solve(self):
        """Evaluate the expression and store the result."""
        try:
            # eval() evaluates the string as a python expression
            self.result = eval(self.expression)
        except Exception as e:
            self.result = f"Error: {e}"

    def display_result(self):
        """Print the expression and the calculated result."""
        if self.result is not None:
            print(f"Expression: {self.expression}")
            print(f"Result: {self.result}")
        else:
            print("The expression has not been solved yet.")

# --- Program Execution ---

# 1. Create an instance (Object) of the class
my_math = ExpressionSolver("10 + 5 * (2^3 - 4)".replace('^', '**'))

# 2. Use the object's methods
my_math.solve()
my_math.display_result()

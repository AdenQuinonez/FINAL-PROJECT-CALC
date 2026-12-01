import operator

from main import userinput


# Dictionary containing mathematical operations

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod
}


class calculation_run(userinput):

    def __init__(self):

        super().__init__()

        self.result = None

    def docalc(self):

        # Make sure there are enough numbers

        if len(self.number) < 2:

            print("Error: Not enough numbers to calculate.")
            return None

        # Make sure the arrays match

        if len(self.number) != len(self.operation) + 1:

            print("Error: Equation contains invalid input.")
            return None

        # Start with the first number

        self.result = self.number[0]

        # Loop through all operations

        for num in range(len(self.operation)):

            current_operation = self.operation[num]

            next_number = self.number[num + 1]

            # Check for division or modulus by zero

            if current_operation in ["/", "%"] and next_number == 0:

                print("Error: Cannot divide by zero.")
                return None

            # Perform selected operation

            self.result = ops[current_operation](
                self.result,
                next_number
            )

        # Return final calculation

        return self.result
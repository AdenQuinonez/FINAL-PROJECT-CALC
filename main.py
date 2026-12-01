
class userinput():

    def __init__(self):

        self.number = []
        self.operation = []
        self.parts = []

        self.runcalc = False
        self.exitinput = False
        self.choiceloop = False

    def getinput(self):

        # Reset arrays for a new calculation

        self.number = []
        self.operation = []
        self.parts = []

        self.exitinput = False

        print("\nSimple Calculator")
        print("Enter x at any prompt to quit.\n")

        # Get the first number

        while True:

            number = input(
                "Enter first number: "
            ).strip()

            if number.lower() == "x":
                self.exitinput = True
                return self.number, self.operation

            try:
                self.numbersint = float(number)
                self.number.append(self.numbersint)
                break

            except ValueError:
                print("Error: Please enter a valid number.")

        # Continue collecting operators and numbers

        while not self.exitinput:

            # Get operator

            operationpick = input(
                "Pick an operator (+, -, *, /, %) or x to quit: "
            ).strip()

            if operationpick.lower() == "x":
                self.exitinput = True
                break

            if operationpick not in ["+", "-", "*", "/", "%"]:
                print("Error: Invalid operator.")
                continue

            # Get next number

            number = input(
                "Enter the next number or x to quit: "
            ).strip()

            if number.lower() == "x":
                self.exitinput = True
                break

            try:
                self.numbersint = float(number)

            except ValueError:
                print("Error: Please enter a valid number.")
                continue

            # Save operator and number together

            self.operation.append(operationpick)
            self.number.append(self.numbersint)

            # Ask whether to continue

            self.choice = input(
                "Type 'yes' to calculate or "
                "'continue' to add to equation, or x to quit: "
            ).strip().lower()

            if self.choice == "yes":
                break

            elif self.choice == "continue":
                continue

            elif self.choice == "x":
                self.exitinput = True
                break

            else:
                print("Error: Invalid choice.")
                print("Calculation will finish.")
                break

        # Build equation using number and operation arrays

        self.parts = []

        for sn in range(len(self.number)):

            self.parts.append(str(self.number[sn]))

            if sn < len(self.operation):
                self.parts.append(self.operation[sn])

        # Display equation

        if self.parts:
            print("\nEquation:", " ".join(self.parts))

        return self.number, self.operation
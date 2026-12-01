from modulecalc import calculation_run


# Create calculator object

runcalc = calculation_run()


# Main program loop

while True:

    # Collect user input

    runcalc.getinput()

    # Check whether user entered enough numbers

    if len(runcalc.number) >= 2:

        # Perform calculation

        result = runcalc.docalc()

        # Display result

        if result is not None:

            print(f"Result: {result}")

    else:

        print("Calculator closed.")

    # Exit program if user chose x

    if runcalc.exitinput:
        print("Thank you for using the calculator.")
        break

    # Ask whether user wants another calculation

    again = input(
        "\nWould you like to perform another calculation? "
        "(yes/no): "
    ).strip().lower()

    if again != "yes":

        print("Thank you for using the calculator.")
        break
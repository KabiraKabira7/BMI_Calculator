while True:
    try:
        weight = float(input("Enter your weight in kilograms: "))
        height = float(input("Enter your height in meters: "))

        if weight <= 0 or height <= 0:
            print("Values must be greater than 0")
            continue

        bmi = weight / (height ** 2)

        print("\n===== BMI RESULT =====")
        print(f"BMI: {bmi:.2f}")

        if bmi < 18.5:
            print("Underweight")
        elif bmi < 25:
            print("Normal weight")
        elif bmi < 30:
            print("Overweight")
        else:
            print("Obese")

    except ValueError:
        print("Please enter valid numbers only")

    choice = input("\nRun again? (y/n): ").lower()
    if choice != "y":
        print("Goodbye!")
        break
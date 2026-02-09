print("Welcome to Grade Calculator!")
x = input("PLEASE ENTER YOUR SCORE: ")
try:
    score = float(x)
    if score >= 90:
        print("Your grade is A")
    elif score >= 80:
        print("Your grade is B")
    elif score >= 70:
        print("Your grade is C")
    elif score >= 60:
        print("Your grade is D")
    else:
        print("Your grade is F")
except ValueError:
    print("Invalid input. Please enter a numeric score.")

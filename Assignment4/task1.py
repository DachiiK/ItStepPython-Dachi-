try:
    age = int(input("Enter your age: "))

    if age < 0:
        print("Invalid age entered.")
    elif age < 5:
        print("Your ticket is free.")
    elif age <= 12:
        print("Your ticket price is $8.")
    elif age <= 64:
        print("Your ticket price is $15.")
    else:
        print("Your ticket price is $10.")
except ValueError:
    print("Please enter a number.")

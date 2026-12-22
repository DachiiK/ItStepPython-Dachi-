age = int(input("Enter your age: "))

if age < 0 or age >= 120:
    print("Invalid age entered")
elif age < 5:
    print("Your ticket is free")
elif age <= 12:
    print("Your ticket price is $8")
elif age <= 64:
    print("Your ticket price is $15")
else:
    print("Your ticket price is $10")

number = int(input("Enter number: "))

is_positive = (number > 0)
is_negative = (number < 0)
is_odd = (number % 2 == 1)

if(is_positive):
    print("The number is positive.")
elif(is_negative):
    print("The number is negative")
else:
    print("The number is zero")
if(is_odd):
    print("The number is odd")
else:
    print("The number is even")
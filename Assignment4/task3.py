correct_pin = 1234
balance = 500.0

pin = int(input("Enter your PIN: "))

if pin == correct_pin:
    requested_amount = float(input("Enter withdrawal amount: "))

    if requested_amount <= balance:
        balance -= requested_amount
        print(f"Withdrawal successful! Remaining balance: ${balance}")
    else:
        print("Amount of your balance isn't enough.")
else:
    print("Incorrect PIN. Access Denied.")

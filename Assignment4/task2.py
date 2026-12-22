cart_total = float(input("Enter cart total: "))
is_vip = False
is_guest = False
promo_code = "SAVE10"

if cart_total >= 50 or is_vip:
    print("You get free shipping")
else:
    print("You have to pay for shipping")

if promo_code and not is_guest:
    discount = cart_total * 0.10
    cart_total -= discount
    print("10% discount applied")
else:
    print("No discount applied")

# Display final price
print(f"Final total price: {cart_total}")

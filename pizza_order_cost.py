# Pizza sizes and base prices:
# Small pizza: $8
# Large pizza: $12
# Toppings: $1 for each additional topping
# Delivery fee:
# $2 for the first 5 miles
# $1 for each additional mile


size = input("What size pizza would you like?(small/large):").lower()

if size == "small":
    price = 8
elif size == "large":
    price = 12
else:
    print("invalid size.Defaulting to small.")
    size = "small"
    price = 8


try:
    topping = int(input("How many toppings would you prefer?($1 each):"))
    if topping < 0:
        print("Negative toppings? Nice try!Setting toppings to 0.")
        topping = 0

except ValueError:
    print("That wasn't a valid number. Setting toppings to 0.")
    topping= 0

price += (topping * 1)
try:
    distance = float(input("Enter delivery distance in miles:"))
    if distance < 0:
        print("Invalid distance. Setting delivery fee to $0")
        delivery_fee = 0.0

    elif distance <= 5:
        delivery_fee = 2.0

    else:
        extra_miles = distance-5
        delivery_fee = 2.0 + (extra_miles * 1)

except ValueError:
    print("Invalid input. Defaulting to standard $2.00 delivery fee.")
    delivery_fee = 2.0


price += delivery_fee


print("\n--- Your Order Summary ---")
print(f"Pizza size:      {size.capitalize()}")
print(f"Toppings:     {topping}")
print(f"Delivery Fee:     ${delivery_fee:.2f}({distance} miles)")
print(f"Total Due:  ${price:.2f} ")
print("Thank you for your order")

def number(prompt, minimum=0, maximum=float("inf"), whole = False ):
    while True:
        try:
            # convert the input(str) to an int or float
            # If the input cannot be converted properly (ValueError), the program goes to except and then to print()
            if whole:
                value = int(input(prompt))
            else:
                value = float(input(prompt))
            # If the input is out of range, then this block is not to be executed
            # At the same time, this does not cause ValueError, so except block is not to be executed too.
            # So the program goes directly to the print() line
            if minimum <= value <= maximum:
                return value # the while loop can stop only when two above-mentioned conditions are both satisfied
        except ValueError: # when the input is neither an integer nor a decimal
            pass
        print("Invalid input, please try again.")

def yes(prompt):
    while True:
        value = int(input(prompt + " (Yes: 1/No: 0): "))
        # the while loop only ends when the user inputs 0 or 1; If not, it prints the message and continues
        if value == 0 or value == 1:
            return bool(value)
        print("Invalid input, please try again.")

# Display a monetary amount.
def money(label, amount):
    print(f"{label}: ${amount:.2f}")


count = 0
revenue = 0
while yes("\nProcess Customer?"):
    count += 1
    print(f"Guest {count}:")
    name = input("Guest Name: ")
    age = number("Age? ", whole=True)
    if age < 21:
        print("Sorry, this guest is not eligible for renting. Please try another guest.")
        continue
    print("Please enter the vehicle category by its number: ")
    category = number("Economy-0; Standard-1; SUV-2; Luxury 3: ", maximum=3, whole=True)
    days = number("Number of days? ", minimum=1, whole=True)
    total_km = number("Total kilometers? ")
    print("Please enter the insurance option by its number: ")
    insurance = number("None-0; Basic-1; Premium-2; Comprehensive-3: ", maximum=3, whole=True)
    is_returning = yes("Returning Customer? ")

    if category == 0:
        rent_rate, daily_km = 55, 150
    if category == 1:
        rent_rate, daily_km = 75, 200
    if category == 2:
        rent_rate, daily_km = 110, 250
    if category == 3:
        rent_rate, daily_km = 200, 300

    basic_price = rent_rate * days
    days_discount = 0.2 if days >= 14 else 0.1 if days >=7 else 0
    loyalty_discount = 0.05 if is_returning else 0

    insurance_fee = 0 if insurance == 0 else 15 if insurance == 1 else 30 if insurance == 2 else 50
    age_subcharge = days * (25 if 21 <= age <= 24 else 0)
    mileage_fee = (0.35 * (total_km - daily_km * days)) if (total_km > daily_km * days) else 0

    subtotal = basic_price * (1 - days_discount) * (1 - loyalty_discount) + insurance_fee + age_subcharge + mileage_fee
    hst = 0.13 * subtotal
    final_charge = hst + subtotal

    print("\nINVOICE:\n")
    money("Basic Price", basic_price)
    print("\nDiscount")
    money("Days Discount", days_discount)
    money("Loyalty Discount", loyalty_discount)
    print("\nAdditional charge:")
    money("Insurance Fee", insurance_fee)
    money("Extra Mileage Fee", mileage_fee)
    money("Age Subcharge", age_subcharge)
    print()
    money("Subtotal", subtotal)
    money("HST", hst)
    money("Final Charge", final_charge)

    revenue += final_charge

print(f"\nTotal Number of Customers: {count}")
money("Total Revenue", revenue)


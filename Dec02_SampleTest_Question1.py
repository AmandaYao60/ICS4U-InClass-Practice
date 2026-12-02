def calculate_price(name, age, destination, travel_class, checked_bags, loyalty_status=False, insurance=False):
    if destination == "Vancouver":
        if travel_class == "Economy":
            original_price = 350
        elif travel_class == "Business":
            original_price = 650
        elif travel_class == "First Class":
            original_price = 950
        else:
            print("Error: please enter a valid travel class")
    elif destination == "Jamaica":
        if travel_class == "Economy":
            original_price = 550
        elif travel_class == "Business":
            original_price = 950
        elif travel_class == "First Class":
            original_price = 1450
        else:
            print("Error: please enter a valid travel class")
    elif destination == "London":
        if travel_class == "Economy":
            original_price = 750
        elif travel_class == "Business":
            original_price = 1250
        elif travel_class == "First Class":
            original_price = 2000
        else:
            print("Error: please enter a valid travel class")
    elif destination == "Dubai":
        if travel_class == "Economy":
            original_price = 1100
        elif travel_class == "Business":
            original_price = 1800
        elif travel_class == "First Class":
            original_price = 2750
        else:
            print("Error: please enter a valid travel class")
    else:
        print("Error: please enter a valid destination")

    if age < 12:
        age_discount = original_price * 0.25
    elif age >= 65:
        age_discount = original_price * - 0.15
    else:
        age_discount = 0

    price = original_price - age_discount

    if loyalty_status:
        loyalty_discount = price * 0.1
    else:
        loyalty_discount = 0

    price -= loyalty_discount

    if age_discount != 0 or loyalty_discount != 0:
        service_fee = round((0.05 * price), 2)
    else:
        service_fee = 0

    price += service_fee

    if checked_bags > 1:
        baggage_charge = (checked_bags - 1) * 45
    else:
        baggage_charge = 0

    price += baggage_charge

    if insurance:
        insurance_fee = 75
    else:
        insurance_fee = 0

    price += insurance_fee

    return{
        "Name": name,
        "Age": age,
        "Destination": destination,
        "Travel Class": travel_class,
        "Loyalty Status": loyalty_status,
        "Checked Bags": checked_bags,
        "Insurance": insurance,
        "Original Ticket Price": original_price,
        "Age Discount": age_discount,
        "Loyalty Discount": loyalty_discount,
        "Baggage Charge": baggage_charge,
        "Insurance Fee": insurance_fee,
        "Service Fee": service_fee,
        "Final Price": price,
    }

Reservations = {
    "Guest1": ["Amanda", 18, "Vancouver", "Business", 2, False, True],
    "Guest2": ["Bianca", 11, "London", "Economy", 3],
    "Guest3": ["Celina", 67, "Jamaica", "First Class", 1, True, True]
}

print(f"The system has {len(Reservations)} reservations in total:")
print()

total_revenue = 0
num = 0
for reservation in Reservations.values():
    results = calculate_price(*reservation)
    num += 1
    print(f"Guest{num}:")
    for result in results.items():
        print(f"    {result[0]}: {result[1]}")
    print()
    total_revenue += results["Final Price"]

print(f"The total revenue is ${total_revenue}.")







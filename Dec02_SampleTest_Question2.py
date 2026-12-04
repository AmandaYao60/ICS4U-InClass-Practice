rooms = {
    "Standard": [150, 2],
    "Deluxe": [225, 3],
    "Executive": [350, 4],
    "Presidential Suite": [600, 6]
}

def collect_information(guest_name):
    information = {}
    information["guest_name"] = guest_name
    information["room_type"] = input("Please enter the room type you want: ")
    while information["room_type"] not in rooms.keys():
        information["room_type"] = input("Please enter a valid room type (Standard/Deluxe/Executive/Presidential Suite): ")
    information["guest_number"] = int(input("Please enter the guest number: "))
    while information["guest_number"] > rooms[information["room_type"]][1] or  information["guest_number"] <= 0:
        print(f"Sorry, the maximum occupancy is {rooms[information['room_type']][1]}.")
        information["guest_number"] = int(input("Please enter a valid number: "))
    information["stay_length"] = int(input("Please enter how many nights the guest will stay: "))
    while information["stay_length"] <= 0:
        information["stay_length"] = int(input("Please enter a valid number of nights the guest will stay: "))
    information["additional_service"] = bool(int(input("Is there any additional service required?(Yes: 1/ No: 0): ")))
    information["is_peak_season"] = bool(int(input("Please enter whether it is a peak season or not (Yes: 1/ No: 0): ")))
    if information["additional_service"]:
         information["is_breakfast"] = bool(int(input("Please enter if the guest(s) need breakfast (Yes: 1/ No: 0): ")))
         information["is_parking"] = bool(int(input("Please enter if the guest(s) need parking (Yes: 1/ No: 0): ")))
         information["is_spa"] = bool(int(input("Please enter if the guest(s) need spa (Yes: 1/ No: 0): ")))
    return information

def calculate_fee(guest_name, room_type, guest_number, stay_length, is_peak_season, additional_service, is_breakfast=False, is_parking=False, is_spa=False):
    print()
    print("Reservation Invoice:")
    print()
    print("Information:")
    for key, value in reservations[guest_name].items():
        print(f"{key}: {value}")
    print()
    print("Accommodation:")

    nightly_rate = rooms[room_type][0]
    print(f"Nightly rate: ${nightly_rate:.2f}")

    price = nightly_rate * stay_length
    print(f"Original Price: ${price:.2f}")

    if is_peak_season:
        print(f"Peak season charge: ${price * 0.2}")
        price *= 1.2

    if stay_length <= 3:
        discount = 0
    elif stay_length <= 6:
        discount = price * 0.1
    elif stay_length <= 13:
        discount = price * 0.15
    else:
        discount = price * 0.25
    print(f"Accommodation discount: -${discount:.2f}")
    price -= discount
    print()

    if additional_service:
        print("Additional Services:")
        if is_breakfast:
            breakfast_charge = 25 * guest_number * stay_length
            print(f"Breakfast charge: ${breakfast_charge:.2f}")
            price += breakfast_charge
        if is_parking:
            parking_charge = 15 * stay_length
            print(f"Parking charge: ${parking_charge:.2f}")
            price += parking_charge
        if is_spa:
            spa_charge = 80 * guest_number
            print(f"Spa access charge: ${spa_charge:.2f}")
            price += spa_charge
    else:
        print("No additional services requested.")
    print()

    print(f"Subtotal: ${price:.2f}")
    tax = round((price * 0.13), 2)
    print(f"HST(13%): ${tax:.2f}")
    price += tax
    print(f"Total price: ${price:.2f}")

reservations = {}
name = input("Please enter the name of the guest: ")
reservations[name] = collect_information(name)
calculate_fee(**reservations[name])





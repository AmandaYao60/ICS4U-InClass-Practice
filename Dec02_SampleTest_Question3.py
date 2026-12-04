account = {
    "password": "2132gH",
    "balance": 2500.0,
    "transaction_count": 0,
    "total_deposits": 0.0,
    "total_withdrawals": 0.0,
    "total_transfers": 0.0,
    "total_fees": 0.0
}

def authenticate():
    count = 1
    input_password = input("Please enter your password: ")
    while input_password != account["password"]:
        if count == 3:
            print("You've reached the maximum number of attempts. The account is locked.")
            return False
        count += 1
        input_password = input("Wrong password. Please enter again: ")
    else:
        print("You have successfully logged in!")
        return True

def view_balance():
    print(f"current balance: ${account['balance']:.2f}")
    print()
    if input("Please press Enter to return to the main menu: ") == "":
        return

def deposit_funds():
    while True:
        user_input = input("Please enter your deposit amount (or press Enter to exit): ")
        if user_input == "":
            return False
        deposit_amount = float(user_input)
        if deposit_amount <= 0:
            print("Error. Please enter valid amount.")
        else:
            account["total_deposits"] += deposit_amount
            account["balance"] += deposit_amount
            account["transaction_count"] += 1
            print(f"successfully deposited: +${deposit_amount:.2f}")
            return True

def withdraw_funds():
    while True:
        user_input = input("Please enter your withdrawal amount (or press Enter to exit): ")
        if user_input == "":
            return False
        withdrawal_amount = float(user_input)
        if withdrawal_amount <= 0:
            print("Error. Please enter valid amount.")
        elif withdrawal_amount > account["balance"]:
            print("Error: the withdrawal amount is greater than balance. Please enter another amount.")
        elif withdrawal_amount + account["total_withdrawals"] > 1000:
            print("Sorry, the maximum withdrawal amount in a session is $1000. Please enter another amount.")
        else:
            account["total_withdrawals"] += withdrawal_amount
            account["balance"] -= withdrawal_amount
            account["transaction_count"] += 1
            print(f"successfully withdrew: -${withdrawal_amount:.2f}")
            return True

def transfer_funds():
    while True:
        user_input = input("Please enter your transfer amount (or press Enter to exit): ")
        if user_input == "":
            return False
        transfer_amount = float(user_input)
        transaction_fee_added = transfer_amount + 2.5
        if transfer_amount <= 0:
            print("Error. Please enter valid amount.")
        elif transaction_fee_added > account["balance"]:
            print("Sorry, the transfer amount is greater than balance. Please enter another amount.")
        else:
            account["total_transfers"] += transfer_amount
            account["balance"] -= transaction_fee_added
            account["transaction_count"] += 1
            account["total_fees"] += 2.5
            print(f"successfully transferred: -${transfer_amount:.2f}")
            print(f"transaction fee applied: $2.50")
            return True

def savings_interest(rate=0.035):
    interest = rate * account["balance"]
    print(f"Current savings interest: ${interest:.2f}")
    print(f"Annual rate: {rate:.1%}")
    print()
    if input("Please press Enter to return to the main menu: ") == "":
        return

def view_summary():
    print(f"Number of successful transactions: {account['transaction_count']}")
    print(f"Total deposits: ${account['total_deposits']:.2f}")
    print(f"Total withdrawals: ${account['total_withdrawals']:.2f}")
    print(f"Total transfers: ${account['total_transfers']:.2f}")
    print(f"Total fees: ${account['total_fees']:.2f}")
    print(f"Current balance: ${account['balance']:.2f}")
    print()
    if input("Please press Enter to return to the main menu: ") == "":
        return

def session():
    while True:
        print('''
            1. View account balance
            2. Deposit funds
            3. Withdraw funds
            4. Transfer funds
            5. Calculate savings interest
            6. View transaction summary
            7. Log out
            '''
        )
        option = int(input("Please enter your choice: "))
        if option == 1:
            view_balance()
        elif option == 2:
            deposit_funds()
        elif option == 3:
            withdraw_funds()
        elif option == 4:
            transfer_funds()
        elif option == 5:
            savings_interest()
        elif option == 6:
            view_summary()
        elif option == 7:
            print("Thank you for using this program!")
            print("Logging out...")
            return
        else:
            print("Please enter a valid option.")


if authenticate():
    session()


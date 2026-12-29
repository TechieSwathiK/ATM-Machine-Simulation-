
# --------------------------------
# ATM MACHINE SIMULATION
# --------------------------------

print("=" * 40)
print("       WELCOME TO PYTHON ATM")
print("=" * 40)

# Account details
account_holder = "Student"
pin = "1234"
balance = 10000
transactions = []

# PIN Verification
def verify_pin():
    attempts = 3

    while attempts > 0:
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == pin:
            print("\nLogin successful!")
            return True
        else:
            attempts -= 1
            print("Incorrect PIN!")
            print("Attempts remaining:", attempts)

    print("Your ATM session is locked.")
    return False


# Check Balance
def check_balance():
    print("\nAvailable Balance: Rs.", balance)


# Cash Withdrawal
def withdraw_money():
    global balance

    amount = int(input("\nEnter withdrawal amount: Rs."))

    if amount <= 0:
        print("Enter a valid amount.")

    elif amount > balance:
        print("Insufficient balance!")

    else:
        balance -= amount
        transactions.append("Withdrawn: Rs." + str(amount))

        print("Please collect your cash.")
        print("Remaining balance: Rs.", balance)


# Cash Deposit
def deposit_money():
    global balance

    amount = int(input("\nEnter deposit amount: Rs."))

    if amount <= 0:
        print("Enter a valid amount.")

    else:
        balance += amount
        transactions.append("Deposited: Rs." + str(amount))

        print("Money deposited successfully!")
        print("Updated balance: Rs.", balance)


# Change PIN
def change_pin():
    global pin

    old_pin = input("Enter your current PIN: ")

    if old_pin == pin:
        new_pin = input("Enter your new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            pin = new_pin
            print("PIN changed successfully!")
        else:
            print("PIN must contain exactly 4 digits.")

    else:
        print("Incorrect current PIN!")


# Mini Statement
def mini_statement():
    print("\n------ MINI STATEMENT ------")

    if len(transactions) == 0:
        print("No transactions available.")

    else:
        for transaction in transactions:
            print(transaction)

    print("----------------------------")
    print("Current Balance: Rs.", balance)


# ATM Main Menu
def atm_menu():

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")
        print("==============================")

        choice = input("Select an option (1-6): ")

        try:
            if choice == "1":
                check_balance()

            elif choice == "2":
                withdraw_money()

            elif choice == "3":
                deposit_money()

            elif choice == "4":
                change_pin()

            elif choice == "5":
                mini_statement()

            elif choice == "6":
                print("\nThank you for using Python ATM!")
                print("Have a nice day!")
                break

            else:
                print("Invalid option! Try again.")

        except ValueError:
            print("Please enter a valid numeric amount.")


# Start ATM
if verify_pin():
    atm_menu()

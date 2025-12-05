ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "a1"

USER_USERNAME = "user"
USER_PASSWORD = "u1"

accounts = {}
# VERIFIACTION KE LIYE


def authenticate():
    print("\n========== WELCOME TO NED BANK ==========")
    print("\n========== LOGIN ==========")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("Admin login successful!\n")
        return "admin"

    elif username == USER_USERNAME and password == USER_PASSWORD:
        print("User login successful!\n")
        return "user"

    else:
        print("Invalid username or password!\n")
        return None


def create_account():
    print("\n-----Create New Account-----")
    acc_no = input("Enter the Account Number = ")

    if acc_no in accounts:
        print("Account is Already exists")
        return

    name = input("Enter account holder name = ")
    balance = float(input("Enter initial balance = "))

    accounts[acc_no] = {"name": name, "balance": balance}
    print("Account create successfully!\n")


def deposit():
    print("\n----Deposit Money ---")
    acc_no = input("Enter account number = ")

    if acc_no not in accounts:
        print("Account does not exists!")
        return

    amount = float(input("enter amount t withdraw"))

    if amount > accounts[acc_no]["balance"]:
        print("Insufficient fund ")
    else:
        accounts[acc_no]["balance"] -= amount
        print("Withdrawal successful!\n")


def view_account():
    print("\n--- Account Information ---")
    acc_no = input("Enter account number: ")

    if acc_no not in accounts:
        print("Account does not exist!")
        return

    print(f"\nAccount Number: {acc_no}")
    print(f"Name: {accounts[acc_no]['name']}")
    print(f"Balance: {accounts[acc_no]['balance']}\n")


while True:
    role = authenticate()

    if role == "admin":  # Admin Menu
        while True:
            print("===== ADMIN MENU =====")
            print("1. Create Account")
            print("2. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                create_account()
            elif choice == "2":
                print("Admin logged out.\n")
                break
            else:
                print("Invalid choice!\n")

    elif role == "user":  # User Menu
        while True:
            print("===== USER MENU =====")
            print("1. Deposit Money")
            print("2. Withdraw Money")
            print("3. View Account Information")
            print("4. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                deposit()
            elif choice == "2":
                withdraw()
            elif choice == "3":
                view_account()
            elif choice == "4":
                print("User logged out.\n")
                break
            else:
                print("Invalid choice!\n")

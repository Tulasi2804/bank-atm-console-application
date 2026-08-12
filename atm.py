class ATM:
    def __init__(self, pin, balance=10000):
        self.pin = pin
        self.balance = balance

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def deposit(self):
        amount = float(input("Enter deposit amount: ₹"))

        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self):
        amount = float(input("Enter withdrawal amount: ₹"))

        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def menu(self):
        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                print("Thank you for using the ATM.")
                break
            else:
                print("Invalid choice. Please try again.")


def main():
    print("===== WELCOME TO ATM =====")

    correct_pin = "1234"
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("Login successful!")
        atm = ATM(correct_pin)
        atm.menu()
    else:
        print("Incorrect PIN.")


if __name__ == "__main__":
    main()

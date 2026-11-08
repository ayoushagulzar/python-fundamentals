import time
import math

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")


def deposit():
    while True:
        try:
            amount = float(input("Enter an amount to be deposited: "))
        except ValueError:
            print("Please enter a valid amount.")
            continue

        if not math.isfinite(amount):       
            print("Please enter a real amount.")
            continue
        if amount <= 0:
            print("Invalid amount! Amount must be greater than zero.")
            continue

        return amount                 


def withdraw(balance):
    while True:
        try:
            amount = float(input("Enter an amount to be withdrawn: "))
        except ValueError:
            print("Please enter a valid amount.")
            continue

        if not math.isfinite(amount):
            print("Please enter a real amount.")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
            continue

        if amount > balance:
            print("Insufficient balance!")
            return balance                  

        return balance - amount


def main():
    balance = 0
    is_running = True

    while is_running:
        print("\n--- Banking Program ---")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("-----------------------\n")

        try:
            choice = int(input("Enter your choice (1-4): "))
        except ValueError:
            print("Please enter a number from 1 to 4.")
            continue

        match choice:
            case 1:
                show_balance(balance)

            case 2:
                balance += deposit()

            case 3:
                balance = withdraw(balance)

            case 4:
                print("Exiting....")
                time.sleep(0.5)
                is_running = False

            case _:
                print("Invalid choice!")
                time.sleep(0.5)

    print("\nThank you!\n")
    time.sleep(0.5)


if __name__ == "__main__":
    main()
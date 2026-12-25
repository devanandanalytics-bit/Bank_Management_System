
from account_operation import (
    create_account,
    view_account_details,
    deposit_money,
    withdraw_money,
    check_balance
)


def menu():
    while True:
        print("\n===== Welcome to Bank Management System =====")
        print("1. Create Account")
        print("2. View Account Details")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            create_account()

        elif choice == "2":
            view_account_details()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            withdraw_money()

        elif choice == "5":
            check_balance()

        elif choice == "6":
            print("Thank you for using Bank Management System!")
            break

        else:
            print("Invalid choice! Please try again.")

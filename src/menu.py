from account_operation import *
def menu():
    while True:
        print("\n Welcome to the Bank Management System ")
        print("1. Create Account")
        print("2. View Account Details")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Exit")

        choice = input("Enter your choice (1-6) : ")

        if choice == "1":
            create_account() # type: ignore
        elif choice == "2":
            view_account_details() # type: ignore
        elif choice == "3":
            deposit_money() # type: ignore
        elif choice == "4":
            withdraw_money() # type: ignore
        elif choice == "5":
            check_balance() # type: ignore
        elif choice == "6":
            print("Thank you for using the Bank Management System. Goodbye!")
            break
        else:
            print("Invalid choice Please try again.")

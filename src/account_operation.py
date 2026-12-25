
from db_config import connect


def create_account():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    balance = float(input("Enter your opening balance: "))

    if balance < 0:
        print("Opening balance cannot be negative.")
        return

    db = connect()
    cursor = db.cursor()

    sql = """
        INSERT INTO accounts (name, email, balance)
        VALUES (%s, %s, %s)
    """
    values = (name, email, balance)

    cursor.execute(sql, values)
    db.commit()
    
    print("Account created successfully!")

    cursor.close()
    db.close()


def view_account_details():
    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()

    print("\nAccount Details:")

    for acc in accounts:
        print(
            f"ID: {acc[0]}, Name: {acc[1]}, "
            f"Email: {acc[2]}, Balance: {acc[3]}"
        )

    cursor.close()
    db.close()


def deposit_money():
    account_id = int(input("Enter your account ID: "))
    amount = float(input("Enter the amount to deposit: "))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE accounts SET balance = balance + %s WHERE id = %s",
        (amount, account_id)
    )

    db.commit()

    if cursor.rowcount > 0:
        print("Deposit Successful!")
    else:
        print("Account not found.")

    cursor.close()
    db.close()


def withdraw_money():
    account_id = int(input("Enter your account ID: "))
    amount = float(input("Enter the amount to withdraw: "))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE id = %s",
        (account_id,)
    )

    result = cursor.fetchone()

    if result and result[0] >= amount:
        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE id = %s",
            (amount, account_id)
        )
        db.commit()
        print("Withdrawal Successful!")
    else:
        print("Insufficient balance or account not found.")

    cursor.close()
    db.close()


def check_balance():
    account_id = int(input("Enter your account ID: "))

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        "SELECT name, balance FROM accounts WHERE id = %s",
        (account_id,)
    )

    result = cursor.fetchone()

    if result:
        print(f"Account Holder: {result[0]}, Balance: {result[1]}")
    else:
        print("Account not found.")

    cursor.close()
    db.close()

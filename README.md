# Bank Account Management System

A simple Bank Account Management System built using **Python and MySQL**. This project allows users to create bank accounts, view account details, deposit money, withdraw money, and check account balances.

## Features

- **Create Account:** Create a new bank account with name, email, and opening balance.
- **View Accounts:** Display all registered bank accounts.
- **Deposit Money:** Add money to an existing account.
- **Withdraw Money:** Withdraw money if sufficient balance is available.
- **Check Balance:** View account holder details and current balance.

## Technologies Used

- Python
- MySQL
- MySQL Connector for Python

## Project Structure

```text
Bank_Management_System/
│
├── db_config.py
├── main.py
├── bank_operations.py
└── README.md
```

## Database Setup

```sql
CREATE DATABASE bank_db;

USE bank_db;

CREATE TABLE accounts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    balance DECIMAL(12,2) DEFAULT 0.00
);
```

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/devanandanalytics-bit/Bank_Management_System.git
```

### Step 2: Install MySQL Connector

```bash
pip install mysql-connector-python
```

### Step 3: Configure Database Connection

Update your `db_config.py` file with your MySQL credentials.

### Step 4: Run the Project

```bash
python main.py
```

## Application Menu

```text
===== BANK MANAGEMENT SYSTEM =====

1. Create Account
2. View All Accounts
3. Deposit Money
4. Withdraw Money
5. Check Balance
6. Exit

Enter your choice:
```

## Learning Outcomes

- Python Functions and Modules
- MySQL Database Connectivity
- CRUD Operations
- SQL INSERT, SELECT and UPDATE Queries
- Python-MySQL Integration
- Database Transactions using COMMIT

## Future Improvements

- Add transaction history.
- Add account login authentication.
- Add PIN-based verification.
- Add account deletion functionality.
- Improve input validation and error handling.

---

## Author

**Devanand Gupta**

GitHub: [devanandanalytics-bit](https://github.com/devanandanalytics-bit)

**Project:** Bank Account Management System

**Technology:** Python + MySQL

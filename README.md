# 🏦 NOVA BANK
### Python Banking Management System

**NOVA BANK** is a desktop-based banking management application developed using **Python, Tkinter, and SQLite**. It provides a graphical user interface where customers can register, log in, manage multiple bank accounts, perform banking transactions, and view their transaction history.

The application demonstrates object-oriented programming, database integration, customer authentication, and graphical user interface development.

This project was developed as part of the **Fluent with Python** course at **Satakunta University of Applied Sciences (SAMK)**.

---

## ✨ Features

### 🔐 Customer Authentication
- Customer registration and login.
- Secure password storage using salted PBKDF2-HMAC-SHA256 hashing.
- Individual customer accounts.
- Customer profile management.

### 💳 Account Management
- Create and manage multiple bank accounts.
- Automatically generated unique account numbers.
- View individual account details and available balances.
- Display an overview of customer accounts.

### 💰 Banking Operations
- Deposit money into an account.
- Withdraw money from an account.
- Transfer money between your own bank accounts.
- Automatically update account balances after successful transactions.

### 📊 Transaction Management
- View complete transaction history.
- Track deposits, withdrawals, and transfers.
- Display transaction amounts, dates, and times.
- Record incoming and outgoing transfers.
- View recent transactions on the dashboard.

### 🛡️ Validation and Data Protection
- Validate transaction amounts.
- Prevent negative or zero-value transactions.
- Prevent withdrawals and transfers exceeding the available balance.
- Verify account ownership before transfers.
- Store customer, account, and transaction information in an SQLite database.

---

## 🖥️ Application Screenshots

The following screenshots demonstrate the graphical user interface and main functionality of NOVA BANK.

### 1. Customer Login

The login interface allows registered customers to securely access their banking accounts.

![NOVA BANK Login](screenshots/login.png)

### 2. Main Dashboard

The dashboard provides an overview of customer accounts, balances, and recent transactions.

![NOVA BANK Dashboard](screenshots/dashboard.png)

### 3. Transaction History

Customers can review their banking activities, including deposits, withdrawals, and transfers with transaction dates and times.

![NOVA BANK Transaction History](screenshots/transactions.png)

### 4. Money Transfer

Customers can transfer money between their own accounts and view the corresponding incoming and outgoing transaction records.

![NOVA BANK Money Transfer](screenshots/transfer.png)

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| SQLite | Database management |
| SQL | Database queries and operations |
| Git | Version control |
| GitHub | Source code hosting and project management |

---

## 📁 Project Structure

```text
Python-Banking-System/
│
├── main.py
├── bank.py
├── bank_account.py
├── login.py
├── database.py
├── README.md
├── .gitignore
│
└── screenshots/
    ├── login.png
    ├── dashboard.png
    ├── transactions.png
    └── transfer.png
```

**Note:** The SQLite database file (`nova_bank.db`) is generated locally when the application runs. It is not included in the GitHub repository.

---

## 🚀 Getting Started

Follow these steps to download and run NOVA BANK on your computer.

### Prerequisites

Before running the application, make sure you have:

- Python 3 installed.
- Tkinter available in your Python installation.
- SQLite support (included with standard Python installations).

### 1. Clone the Repository

```bash
git clone https://github.com/puja0711/Python-Banking-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Python-Banking-System
```

### 3. Run the Application

```bash
python main.py
```

**Ubuntu users:** If Tkinter is not installed, you can install it using:

```bash
sudo apt install python3-tk
```

---

## 👤 How to Register, Log In, and Use NOVA BANK

NOVA BANK allows each user to create their own customer account and explore the available banking features.

### 1. Launch the Application

Run the application using:

```bash
python main.py
```

The NOVA BANK login window will appear.

### 2. Register a New Customer

- Select the registration option on the login screen.
- Enter the required customer information.
- Create your login credentials.
- Complete the registration process.

### 3. Log In

- Return to the login screen.
- Enter your registered credentials.
- Log in to access your personal banking dashboard.

### 4. Explore the Dashboard

After logging in, customers can:

- View their account overview and total balance.
- Check recent transactions.
- Access their customer profile.
- Open the account management section.

### 5. Manage Bank Accounts

From the My Accounts section, customers can:

- View their existing accounts.
- Create additional bank accounts.
- Check individual account balances.
- Select an account for banking operations.

### 6. Perform Banking Transactions

**Deposit Money**
- Select an account.
- Choose Deposit.
- Enter the amount.
- Complete the transaction.

**Withdraw Money**
- Select an account.
- Choose Withdraw.
- Enter the withdrawal amount.
- Complete the transaction if sufficient funds are available.

**Transfer Money**
- Select the source account.
- Click Transfer Money.
- Enter the destination account number.
- Enter the transfer amount.
- Complete the transfer.

Successful transfers update both account balances and create corresponding incoming and outgoing transaction records.

### 7. View Transaction History

Customers can review their transaction history and check transaction types, amounts, dates, and times.

### 8. Sign Out

Use the sign-out option when finished to leave the customer session.

**Important:** New users should register their own customer accounts when testing the application. No personal login credentials or private banking data are provided in this repository.

---

## 🔒 Security and Validation

NOVA BANK includes several basic security and validation measures:

- Passwords are stored as salted PBKDF2-HMAC-SHA256 hashes rather than plain text.
- Customer account access is checked before performing banking operations.
- Transactions require valid positive amounts.
- Withdrawals and transfers are rejected when the available balance is insufficient.
- Transfers validate the ownership of source and destination accounts.
- Banking information is stored using SQLite.

**Disclaimer:** NOVA BANK is an educational project developed for learning purposes. It is not a real banking application and should not be used for real-world financial transactions or to store real financial information.

---

## 🎓 Learning Outcomes

Through this project, I practised and applied:

- Object-oriented programming using Python classes and objects.
- Developing graphical user interfaces with Tkinter.
- Connecting Python applications to SQLite databases.
- Performing database operations using SQL.
- Implementing customer registration and authentication.
- Managing multiple bank accounts.
- Handling deposits, withdrawals, and money transfers.
- Maintaining transaction history.
- Implementing input validation and error handling.
- Organizing a Python project into multiple modules.
- Using Git and GitHub for version control and project development.

---

## 👩‍💻 Author

**Puja Acharya**

Data Engineering (Artificial Intelligence)  
Satakunta University of Applied Sciences (SAMK)

**Course:** Fluent with Python  
**Project:** Python Banking Management System

---

<div align="center">

### 🏦 NOVA BANK

**Simple Banking. Smart Management.**

*Developed with Python and a passion for learning.*

</div>

# ==================================================
# NOVA BANK
# File: database.py
# Description: Manages customer, account and transaction data.
# Project: Python Banking Management System
# ==================================================

# Import SQLite to store banking information permanently.
import sqlite3

# Import hashlib and os for secure password hashing.
import hashlib
import os

# Import hmac to compare password hashes securely.
import hmac

# Import datetime to record transaction dates and times.
from datetime import datetime


class Database:
    """Manage the NOVA BANK SQLite database."""

    def __init__(self):
        # Create the database file in the project folder.
        self.database_name = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "nova_bank.db"
        )

        # Create the database tables if they do not exist.
        self.create_tables()

    def connect(self):
        """Create and return a database connection."""

        connection = sqlite3.connect(self.database_name)

        # Enable foreign key relationships.
        connection.execute("PRAGMA foreign_keys = ON")

        return connection

    def create_tables(self):
        """Create the required database tables."""

        with self.connect() as connection:

            # Create the customer registration table.
            connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    password_salt TEXT NOT NULL
                )
            """)

            # Create the bank accounts table.
            connection.execute("""
                CREATE TABLE IF NOT EXISTS accounts (
                    account_number INTEGER PRIMARY KEY,
                    user_id INTEGER NOT NULL,
                    account_holder TEXT NOT NULL,
                    balance REAL NOT NULL DEFAULT 0.0,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)

            # Create the transaction history table.
            connection.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    account_number INTEGER NOT NULL,
                    transaction_type TEXT NOT NULL,
                    amount REAL NOT NULL,
                    balance REAL NOT NULL,
                    transaction_date TEXT NOT NULL,
                    FOREIGN KEY (account_number)
                        REFERENCES accounts(account_number)
                )
            """)

    # ==================================================
    # PASSWORD SECURITY
    # ==================================================

    def hash_password(self, password, salt=None):
        """Create a secure hash of a customer password."""

        # Generate a random salt for a new password.
        if salt is None:
            salt = os.urandom(16).hex()

        # Convert the password into a secure hash.
        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            600000
        ).hex()

        return password_hash, salt

    # ==================================================
    # CUSTOMER REGISTRATION
    # ==================================================

    def register_user(
        self, first_name, last_name, email, username, password
    ):
        """Save a new customer in the database."""

        password_hash, salt = self.hash_password(password)

        try:
            with self.connect() as connection:

                connection.execute("""
                    INSERT INTO users (
                        first_name,
                        last_name,
                        email,
                        username,
                        password_hash,
                        password_salt
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    first_name,
                    last_name,
                    email,
                    username,
                    password_hash,
                    salt
                ))

            return True

        except sqlite3.IntegrityError:
            return False

    def username_exists(self, username):
        """Check whether a username is already registered."""

        with self.connect() as connection:

            result = connection.execute(
                "SELECT 1 FROM users WHERE username = ?",
                (username,)
            ).fetchone()

        return result is not None

    # ==================================================
    # CUSTOMER LOGIN
    # ==================================================

    def authenticate_user(self, username, password):
        """Check customer login details."""

        with self.connect() as connection:

            user = connection.execute("""
                SELECT
                    id,
                    first_name,
                    last_name,
                    email,
                    username,
                    password_hash,
                    password_salt
                FROM users
                WHERE username = ?
            """, (username,)).fetchone()

        # Return None if the username does not exist.
        if user is None:
            return None

        # Retrieve the saved password hash and salt.
        saved_hash = user[5]
        saved_salt = user[6]

        # Hash the password entered during login.
        entered_hash, _ = self.hash_password(
            password,
            saved_salt
        )

        # Compare the password hashes securely.
        if not hmac.compare_digest(saved_hash, entered_hash):
            return None

        # Return the authenticated customer's details.
        return {
            "id": user[0],
            "first_name": user[1],
            "last_name": user[2],
            "email": user[3],
            "username": user[4],
            "accounts": []
        }

    # ==================================================
    # CREATE BANK ACCOUNT
    # ==================================================

    def create_account(self, user_id, account_holder):
        """Create and save a new bank account."""

        with self.connect() as connection:

            # Generate the next unique account number.
            result = connection.execute("""
                SELECT MAX(account_number) FROM accounts
            """).fetchone()

            account_number = (
                1001 if result[0] is None else result[0] + 1
            )

            # Save the new account.
            connection.execute("""
                INSERT INTO accounts (
                    account_number,
                    user_id,
                    account_holder,
                    balance
                )
                VALUES (?, ?, ?, 0.0)
            """, (
                account_number,
                user_id,
                account_holder
            ))

        return account_number

    # ==================================================
    # LOAD CUSTOMER ACCOUNTS
    # ==================================================

    def get_accounts(self, user_id):
        """Load all accounts and transactions for one customer."""

        accounts = []

        with self.connect() as connection:

            account_rows = connection.execute("""
                SELECT account_number, account_holder, balance
                FROM accounts
                WHERE user_id = ?
                ORDER BY account_number
            """, (user_id,)).fetchall()

            for row in account_rows:

                account_number, account_holder, balance = row

                transaction_rows = connection.execute("""
                    SELECT
                        transaction_type,
                        amount,
                        balance,
                        transaction_date
                    FROM transactions
                    WHERE account_number = ?
                    ORDER BY id
                """, (account_number,)).fetchall()

                transactions = []

                for transaction in transaction_rows:

                    transactions.append({
                        "type": transaction[0],
                        "amount": transaction[1],
                        "balance": transaction[2],
                        "date": transaction[3]
                    })

                accounts.append({
                    "account_number": account_number,
                    "account_holder": account_holder,
                    "balance": balance,
                    "transactions": transactions
                })

        return accounts

    # ==================================================
    # SAVE TRANSACTION
    # ==================================================

    def save_transaction(
        self, user_id, account_number,
        transaction_type, amount, balance
    ):
        """Save an account balance and its transaction."""

        with self.connect() as connection:

            # Check that the account belongs to this customer.
            account = connection.execute("""
                SELECT account_number
                FROM accounts
                WHERE account_number = ? AND user_id = ?
            """, (account_number, user_id)).fetchone()

            if account is None:
                return False

            # Update the account balance.
            connection.execute("""
                UPDATE accounts
                SET balance = ?
                WHERE account_number = ? AND user_id = ?
            """, (balance, account_number, user_id))

            # Record the transaction.
            connection.execute("""
                INSERT INTO transactions (
                    account_number,
                    transaction_type,
                    amount,
                    balance,
                    transaction_date
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                account_number,
                transaction_type,
                amount,
                balance,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

        return True


    # ==================================================
    # TRANSFER MONEY BETWEEN ACCOUNTS
    # ==================================================

    def transfer_money(
        self, user_id, source_account, destination_account, amount
    ):
        """Transfer money between two accounts belonging to one customer."""

        # Validate the transfer details.
        if amount <= 0:
            return False, "Transfer amount must be positive."

        if source_account == destination_account:
            return False, "Cannot transfer to the same account."

        with self.connect() as connection:

            # Check that both accounts belong to this customer.
            accounts = connection.execute("""
                SELECT account_number, balance
                FROM accounts
                WHERE user_id = ?
                AND account_number IN (?, ?)
            """, (
                user_id,
                source_account,
                destination_account
            )).fetchall()

            if len(accounts) != 2:
                return False, "One or both accounts were not found."

            balances = {
                row[0]: row[1] for row in accounts
            }

            source_balance = balances[source_account]
            destination_balance = balances[destination_account]

            # Check that the source account has enough money.
            if amount > source_balance:
                return False, "Insufficient balance."

            # Calculate the updated balances.
            new_source_balance = source_balance - amount
            new_destination_balance = destination_balance + amount

            # Update both account balances.
            connection.execute("""
                UPDATE accounts
                SET balance = ?
                WHERE account_number = ?
            """, (new_source_balance, source_account))

            connection.execute("""
                UPDATE accounts
                SET balance = ?
                WHERE account_number = ?
            """, (new_destination_balance, destination_account))

            # Record the outgoing transfer.
            connection.execute("""
                INSERT INTO transactions (
                    account_number,
                    transaction_type,
                    amount,
                    balance,
                    transaction_date
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                source_account,
                f"Transfer Out to {destination_account}",
                amount,
                new_source_balance,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

            # Record the incoming transfer.
            connection.execute("""
                INSERT INTO transactions (
                    account_number,
                    transaction_type,
                    amount,
                    balance,
                    transaction_date
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                destination_account,
                f"Transfer In from {source_account}",
                amount,
                new_destination_balance,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

        return True, "Transfer completed successfully."


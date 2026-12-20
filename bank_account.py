
# --------------------------------------------------
# Banking System
# File: bank_account.py
# Description: Defines the BankAccount class.
# --------------------------------------------------


class BankAccount:
    """
    Represents a single bank account.

    Each bank account has:
    - An account number
    - An account holder's name
    - An account balance
    """

    def __init__(self, account_number, account_holder, balance=0.0):
        """
        Initialize a new bank account.

        Parameters:
            account_number: Unique number of the account.
            account_holder: Name of the account owner.
            balance: Initial account balance (default is 0).
        """

        # Store the account details as object attributes
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        # Store the transaction history of this account.
        self.transactions = []

    
    
    def deposit(self, amount):
        """Deposit money and record the transaction."""

        # Check that the deposit amount is positive.
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
            return False

        # Update the account balance.
        self.balance += amount

        # Record the successful deposit.
        self.transactions.append({
            "type": "Deposit",
            "amount": amount,
            "balance": self.balance
        })

        print(f"Successfully deposited €{amount:.2f}.")

        # Tell the GUI that the deposit succeeded.
        return True

    def withdraw(self, amount):
        """Withdraw money and record the transaction."""

        # Check that the withdrawal amount is positive.
        if amount <= 0:
            print("Error: Withdrawal amount must be positive.")
            return False

        # Check whether sufficient funds are available.
        if amount > self.balance:
            print("Error: Insufficient balance.")
            return False

        # Update the account balance.
        self.balance -= amount

        # Record the successful withdrawal.
        self.transactions.append({
            "type": "Withdrawal",
            "amount": amount,
            "balance": self.balance
        })

        print(f"Successfully withdrew €{amount:.2f}.")

        # Tell the GUI that the withdrawal succeeded.
        return True

    
    def display_transaction_history(self):
        """Display all transactions for this bank account."""

        # Check whether any transactions exist.
        if not self.transactions:
            print("\nNo transactions found.")
            return

        print("\n========== TRANSACTION HISTORY ==========")
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")

        # Display each recorded transaction.
        for transaction in self.transactions:
            print("-----------------------------------")
            print("Transaction Type:", transaction["type"])
            print(f"Amount: €{transaction['amount']:.2f}")
            print(
                f"Balance After Transaction: "
                f"€{transaction['balance']:.2f}"
            )

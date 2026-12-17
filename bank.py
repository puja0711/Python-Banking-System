
# --------------------------------------------------
# Banking System
# File: bank.py
# Description: Manages multiple bank accounts.
# --------------------------------------------------

class Bank:
    """
    Represents a bank that manages multiple accounts.
    """

    def __init__(self):
        # Store all bank account objects in a dictionary.
        # The account number will be the dictionary key.
        self.accounts = {}

        # Starting number for generating unique account numbers.
        self.next_account_number = 1001

    def create_account(self, account_holder):
        """
        Create a new bank account for a customer.
        """

        # Import the BankAccount class.
        from bank_account import BankAccount

        # Generate a unique account number.
        account_number = self.next_account_number

        # Create a new bank account with a zero balance.
        new_account = BankAccount(account_number, account_holder)

        # Store the account in the bank's dictionary.
        self.accounts[account_number] = new_account

        # Increase the number for the next account.
        self.next_account_number += 1

        # Display account creation details.
        print("\n========== ACCOUNT CREATED ==========")
        print("Account Number:", account_number)
        print("Account Holder:", account_holder)
        print("Initial Balance: €0.00")

        # Return the newly created account.
        return new_account

    def get_account(self, account_number):
        """
        Find and return an account using its account number.
        """

        # Return the account if it exists.
        # Otherwise, return None.
        return self.accounts.get(account_number)

    
    def check_balance(self, account_number):
        """
        Check the balance of a selected bank account.
        """

        # Find the requested account.
        account = self.get_account(account_number)

        # Check whether the account exists.
        if account is None:
            print("\nError: Account not found.")
            return

        # Display the account balance.
        print("\n========== ACCOUNT BALANCE ==========")
        print("Account Number:", account.account_number)
        print("Account Holder:", account.account_holder)
        print(f"Available Balance: €{account.balance:.2f}")


    def display_all_accounts(self):
        """
        Display details of all bank accounts.
        """

        # Check whether any accounts exist.
        if not self.accounts:
            print("\nNo bank accounts have been created yet.")
            return

        print("\n========== ALL BANK ACCOUNTS ==========")

        # Loop through all stored bank account objects.
        for account in self.accounts.values():
            print("-----------------------------------")
            print("Account Number:", account.account_number)
            print("Account Holder:", account.account_holder)
            print(f"Balance: €{account.balance:.2f}")


# --------------------------------------------------
# Banking System
# File: main.py
# Description: Tests the Bank class.
# --------------------------------------------------

# Import the Bank class.
from bank import Bank


# Create a bank object.
my_bank = Bank()


# Test 1: Create the first bank account.
print("\n========== TEST 1: CREATE ACCOUNT ==========")
account1 = my_bank.create_account("Alex")


# Test 2: Create the second bank account.
print("\n========== TEST 2: CREATE ANOTHER ACCOUNT ==========")
account2 = my_bank.create_account("Sarah")


# Test 3: Find an account using its account number.
print("\n========== TEST 3: FIND ACCOUNT ==========")
found_account = my_bank.get_account(1001)

if found_account:
    print("Account found successfully!")
    print("Account Holder:", found_account.account_holder)
    print("Account Number:", found_account.account_number)
else:
    print("Account not found.")


# Test 4: Display all bank accounts.
print("\n========== TEST 4: DISPLAY ALL ACCOUNTS ==========")
my_bank.display_all_accounts()

# Test 5: Check the balance of an account.
print("\n========== TEST 5: CHECK ACCOUNT BALANCE ==========")
my_bank.check_balance(1001)


# Test 6: Test transaction history.
print("\n========== TEST 6: TRANSACTION HISTORY ==========")

# Create a test account.
test_account = my_bank.get_account(1001)

# Deposit money.
test_account.deposit(500)

# Withdraw money.
test_account.withdraw(150)

# Display transaction history.
print("\nTransaction History:")

for transaction in test_account.transactions:
    print("-----------------------------------")
    print("Transaction Type:", transaction["type"])
    print(f"Amount: €{transaction['amount']:.2f}")
    print(f"Balance After Transaction: €{transaction['balance']:.2f}")

# Test 7: Display transaction history using the class method.
print("\n========== TEST 7: DISPLAY TRANSACTION HISTORY ==========")

test_account.display_transaction_history()
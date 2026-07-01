"""
Virtual Bank System
====================
A simple console-based banking system built with Object-Oriented Programming (OOP).

This project demonstrates core OOP concepts:
- Encapsulation: account data (balance, transactions) is managed inside the class.
- Composition: a Bank object "has" multiple BankAccount objects.
- Abstraction: the user interacts through simple methods (deposit, withdraw, transfer...)
  without needing to know how they are implemented internally.

Author: <your name here>
"""


class BankAccount:
    """
    Represents a single customer's bank account.

    Each account keeps track of the owner's info, balance, currency,
    and a history of all transactions (deposits, withdrawals, transfers).
    """

    def __init__(self, first_name, last_name, id_number, currency="ILS"):
        """
        Initialize a new bank account with a starting balance of 0.

        Args:
            first_name (str): Account owner's first name.
            last_name (str): Account owner's last name.
            id_number (str): Unique ID number used to identify the account.
            currency (str): Currency used for this account (default "ILS").
        """
        self.first_name = first_name
        self.last_name = last_name
        self.id_number = id_number
        self.currency = currency
        self.balance = 0

        # Each transaction is stored as a dictionary instead of a plain string.
        # This makes it much easier and safer to calculate statistics later,
        # since we don't need to parse text to extract numbers.
        # Example entry: {"type": "Deposit", "amount": 100.0, "description": "salary"}
        self.transactions = []

    def show_balance(self):
        """Print the current balance of the account."""
        print(f"Current balance: {self.balance} {self.currency}")

    def deposit(self, amount, description=""):
        """
        Add money to the account and record the transaction.

        Args:
            amount (float): Amount of money to deposit. Must be positive.
            description (str): Optional note about the deposit (e.g. "salary").
        """
        self.balance += amount
        self.transactions.append({
            "type": "Deposit",
            "amount": amount,
            "description": description
        })

    def withdraw(self, amount, description=""):
        """
        Remove money from the account, if there is enough balance.

        Args:
            amount (float): Amount of money to withdraw.
            description (str): Optional note about the withdrawal.
        """
        if amount > self.balance:
            print("Not enough money")
            return

        self.balance -= amount
        self.transactions.append({
            "type": "Withdraw",
            "amount": amount,
            "description": description
        })

    def transfer_money(self, amount, target_account):
        """
        Transfer money from this account to another account.

        This is implemented using the existing withdraw/deposit methods,
        so the transfer is automatically recorded as two linked transactions
        (a withdrawal here, and a deposit in the target account).

        Args:
            amount (float): Amount to transfer.
            target_account (BankAccount): The account receiving the money.
        """
        if amount > self.balance:
            print("Not enough money for transfer")
            return

        self.withdraw(amount, description=f"Transfer to {target_account.first_name}")
        target_account.deposit(amount, description=f"Transfer from {self.first_name}")

        print(f"Transferred {amount} to {target_account.first_name} {target_account.last_name}")

    def _format_entry(self, entry):
        """
        Build a human-readable string for a single transaction dict.
        (Internal helper method, used by get_statement/show_transactions/etc.)
        """
        sign = "+" if entry["type"] == "Deposit" else "-"
        line = f"{entry['type']}: {sign}{entry['amount']} {self.currency}"
        if entry["description"]:
            line += f" ({entry['description']})"
        return line

    def get_statement(self):
        """Print a full statement: every transaction plus the current balance."""
        print(f"\n--- Statement for {self.first_name} {self.last_name} ---")
        for entry in self.transactions:
            print(self._format_entry(entry))
        print(f"Current balance: {self.balance}")

    def show_transactions(self):
        """Print all transactions for this account."""
        print(f"\nTransactions for {self.first_name}:")
        for entry in self.transactions:
            print(self._format_entry(entry))

    def show_last_transactions(self, n=5):
        """
        Print only the last `n` transactions (most recent activity).

        Args:
            n (int): Number of recent transactions to show (default 5).
        """
        print(f"\nLast {n} transactions for {self.first_name}:")
        for entry in self.transactions[-n:]:
            print(self._format_entry(entry))

    def get_statistics(self):
        """
        Print statistics about this account's activity:
        number/total/average of deposits and withdrawals.

        Note: this now reads amounts directly from the transaction
        dictionaries (entry["amount"]) instead of parsing text strings,
        which avoids bugs when descriptions contain numbers or symbols.
        """
        deposits = [t for t in self.transactions if t["type"] == "Deposit"]
        withdrawals = [t for t in self.transactions if t["type"] == "Withdraw"]

        total_deposits = len(deposits)
        total_withdrawals = len(withdrawals)

        sum_deposits = sum(t["amount"] for t in deposits)
        sum_withdrawals = sum(t["amount"] for t in withdrawals)

        avg_deposit = sum_deposits / total_deposits if total_deposits else 0
        avg_withdrawal = sum_withdrawals / total_withdrawals if total_withdrawals else 0

        print("\n--- Account Statistics ---")
        print(f"Number of deposits: {total_deposits}")
        print(f"Number of withdrawals: {total_withdrawals}")
        print(f"Total deposits: {sum_deposits}")
        print(f"Total withdrawals: {sum_withdrawals}")
        print(f"Average deposit: {avg_deposit:.2f}")
        print(f"Average withdrawal: {avg_withdrawal:.2f}")

    def save_statement_to_file(self):
        """Save the account's full statement to a .txt file."""
        filename = f"statement_{self.first_name}_{self.last_name}.txt"
        with open(filename, "w") as f:
            f.write(f"Statement for {self.first_name} {self.last_name}\n")
            for entry in self.transactions:
                f.write(self._format_entry(entry) + "\n")
            f.write(f"Current balance: {self.balance}\n")

        print(f"Statement saved to {filename}")


class Bank:
    """
    Represents the bank itself, which manages a collection of BankAccount objects.
    """

    def __init__(self, bank_name):
        """
        Args:
            bank_name (str): Name of the bank.
        """
        self.bank_name = bank_name
        self.accounts = []

    def open_account(self, first_name, last_name, id_number, currency="ILS"):
        """
        Create a new BankAccount and add it to the bank's list of accounts.
        """
        account = BankAccount(first_name, last_name, id_number, currency)
        self.accounts.append(account)
        print(f"Account opened for {first_name} {last_name} | Currency: {currency}")

    def find_account(self, id_number):
        """
        Search for an account by ID number.

        Returns:
            BankAccount if found, otherwise None (and prints a message).
        """
        for account in self.accounts:
            if account.id_number == id_number:
                return account
        print("Account not found")
        return None

    def bank_statistics(self):
        """Print overall statistics across all accounts in the bank."""
        total_balance = sum(acc.balance for acc in self.accounts)
        avg_balance = total_balance / len(self.accounts) if self.accounts else 0

        print(f"Total accounts: {len(self.accounts)}")
        print(f"Total deposits in bank: {total_balance}")
        print(f"Average balance: {avg_balance:.2f}")


def get_valid_amount(prompt="Amount: "):
    """
    Ask the user for a positive numeric amount, re-prompting on invalid input.

    This centralizes the try/except + validation logic that was previously
    repeated in several places in the menu loop.

    Returns:
        float: A valid, positive amount entered by the user.
    """
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Amount must be greater than zero")
                continue
            return amount
        except ValueError:
            print("Invalid amount, please enter a number")


def print_menu():
    """Display the main menu options."""
    print("\n==== MENU ====")
    print("1. Open Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Show Balance")
    print("5. Show Transactions")
    print("6. Show Last Transactions")
    print("7. Save Statement")
    print("8. Account Statistics")
    print("9. Bank Statistics")
    print("10. Transfer Money")
    print("11. Exit")


def main():
    """Run the interactive console menu for the virtual bank."""
    bank = Bank("Virtual Bank")

    while True:
        print_menu()
        choice = input("Choose option: ")

        if choice == "1":
            first = input("First name: ")
            last = input("Last name: ")
            id_num = input("ID number: ")
            bank.open_account(first, last, id_num)

        elif choice == "2":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                amount = get_valid_amount()
                account.deposit(amount)

        elif choice == "3":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                amount = get_valid_amount()
                account.withdraw(amount)

        elif choice == "4":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                account.show_balance()

        elif choice == "5":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                account.show_transactions()

        elif choice == "6":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                n = int(input("How many last transactions? "))
                account.show_last_transactions(n)

        elif choice == "7":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                account.save_statement_to_file()

        elif choice == "8":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                account.get_statistics()

        elif choice == "9":
            bank.bank_statistics()

        elif choice == "10":
            id_num = input("ID number: ")
            account = bank.find_account(id_num)
            if account:
                target_id = input("Target account ID: ")
                target = bank.find_account(target_id)
                if target:
                    amount = get_valid_amount("Amount to transfer: ")
                    account.transfer_money(amount, target)
                else:
                    print("Target account not found")

        elif choice == "11":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


# Only run the interactive menu when this file is executed directly,
# not when it's imported as a module elsewhere.
if __name__ == "__main__":
    main()

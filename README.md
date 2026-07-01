# Virtual Bank System 🏦

A simple console-based **Virtual Bank** built in Python using **Object-Oriented Programming (OOP)**.
This project simulates basic banking operations: opening accounts, deposits, withdrawals,
transfers between accounts, transaction history, and statistics — all through an interactive
command-line menu.

## Features

- 🧑‍💼 Open new bank accounts (with custom currency support)
- 💰 Deposit and withdraw money with input validation
- 🔄 Transfer money between accounts
- 📜 View full transaction history or just the last N transactions
- 📊 Per-account statistics (total/average deposits & withdrawals)
- 🏦 Bank-wide statistics (total accounts, total balance, average balance)
- 💾 Export an account statement to a `.txt` file

## OOP Concepts Demonstrated

| Concept | Where it's used |
|---|---|
| **Encapsulation** | `BankAccount` manages its own balance and transaction list internally |
| **Composition** | `Bank` holds a list of `BankAccount` objects |
| **Abstraction** | Users interact via simple methods (`deposit`, `withdraw`, `transfer_money`) without needing to know the internal implementation |
| **Separation of concerns** | Menu/UI logic (`main()`) is kept separate from business logic (`Bank`, `BankAccount`) |

## Project Structure

```
.
├── bank_system.py   # Main source file (Bank and BankAccount classes + CLI menu)
└── README.md        # This file
```

## How to Run

Requires Python 3.7+.

```bash
python3 bank_system.py
```

You'll see an interactive menu:

```
==== MENU ====
1. Open Account
2. Deposit
3. Withdraw
4. Show Balance
5. Show Transactions
6. Show Last Transactions
7. Save Statement
8. Account Statistics
9. Bank Statistics
10. Transfer Money
11. Exit
```

## Example Usage

```
Choose option: 1
First name: Ali
Last name: Ben
ID number: 123
Account opened for Ali Ben | Currency: ILS

Choose option: 2
ID number: 123
Amount: 500
```

## Possible Future Improvements

- Persist accounts/transactions to a file or database (currently in-memory only)
- Add account types (savings, checking) with different rules
- Add basic authentication (PIN/password) per account
- Add unit tests (e.g. with `pytest`)

## Author

<your name here>

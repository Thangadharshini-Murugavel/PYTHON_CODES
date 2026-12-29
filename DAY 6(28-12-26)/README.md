# 🏦 Smart Banking System

A console-based banking application developed using **Python** that simulates essential banking operations with Object-Oriented Programming, JSON file handling, custom exceptions, decorators and generators.

## 📌 Project Overview

The Smart Banking System provides a simple way to manage customers, bank accounts and financial transactions. It supports Savings and Current accounts, performs banking operations and maintains transaction records using JSON files for persistent storage.

## ✨ Features

- **Customer Management** – Register customers and search customer records.
- **Account Management** – Create Savings and Current accounts.
- **Deposit** – Deposit money into bank accounts.
- **Withdrawal** – Withdraw money with account balance validations.
- **Fund Transfer** – Transfer money between accounts.
- **Balance Enquiry** – Check account balances.
- **Transaction History** – View account-wise transaction records.
- **Monthly Reports** – Generate monthly transaction summaries.
- **Data Persistence** – Store customer, account and transaction data using JSON files.
- **Input Validation** – Validate customer details and transaction amounts.
- **Transaction Logging** – Track banking operations using a custom decorator.

## 🛠️ Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON File Handling
- Regular Expressions
- Exception Handling
- Decorators
- Generators
- Python Modules and Packages

## 📂 Project Structure

```text
Smart_Banking/
│
├── data/
│   ├── accounts.json
│   ├── counters.json
│   ├── customers.json
│   └── transactions.json
│
├── models/
│   ├── account.py
│   └── customer.py
│
├── services/
│   ├── banking.py
│   └── transactions.py
│
├── utils/
│   ├── decorators.py
│   └── validators.py
│
├── main.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Thangadharshini-Murugavel/PYTHON_CODES.git
```

### 2. Navigate to the project directory

```bash
cd PYTHON_CODES/"DAY 6(28-12-26)"/Smart_Banking
```

### 3. Run the application

Python 3.10 or later is recommended.

```bash
python main.py
```

## 💾 Data Storage

The application uses JSON files to store data:

| File | Purpose |
|---|---|
| customers.json | Customer information |
| accounts.json | Bank account details |
| transactions.json | Transaction records |
| counters.json | ID counters |

Data is maintained locally using JSON file handling.

## 🧠 Python Concepts Applied

| Concept | Application |
|---|---|
| Classes and Objects | Customer and Account models |
| Inheritance | Savings and Current accounts |
| Encapsulation | Account data and operations |
| Custom Exceptions | Banking-specific error handling |
| Decorators | Transaction logging |
| Generators | Lazy transaction history |
| Regular Expressions | Email and phone validation |
| JSON | Persistent data storage |
| Iterators | Transaction processing |

## 🎯 Learning Outcome

This project helped strengthen my understanding of advanced Python programming concepts by applying them to a practical banking application.

It demonstrates how Python modules, OOP principles, validation, exception handling and file handling can work together in a structured project.

## 👩‍💻 Developer

**Thangadharshini Murugavel**

- GitHub: [Thangadharshini-Murugavel](https://github.com/Thangadharshini-Murugavel)
- LinkedIn: [Thangadharshini Murugavel](https://linkedin.com/in/thadharshini-murugavel)

---

⭐ If you find this project interesting, feel free to explore the repository!

# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

import re


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4.0      # class variable (% per annum)
    OVERDRAFT_LIMIT = 0      # no overdraft allowed (protection)

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---------- properties ----------
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ---------- helpers ----------
    def _log(self, kind, amount, note=""):
        self.history.append((kind, amount, self.__balance, note))

    # ---------- operations ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if self.__balance - amount < -self.OVERDRAFT_LIMIT:
            raise ValueError(f"Insufficient funds (balance: {self.__balance:.2f})")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = ("TRANSFER-OUT", amount, self.__balance, f"to {other.account_number}")
        other.history[-1] = ("TRANSFER-IN", amount, other.balance, f"from {self.account_number}")

    def show_history(self):
        print(f"\nHistory for {self.account_number} ({self.holder})")
        for kind, amt, bal, note in self.history:
            print(f"  {kind:<13}{amt:>10.2f}  balance={bal:>10.2f}  {note}")

    def __str__(self):
        return f"[{self.account_number}] {self.holder:<12} Balance: {self.__balance:,.2f}"

    # ---------- class / static methods ----------
    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return bool(re.fullmatch(r"AC\d{6}", number))


accounts = {}


def find(prompt="Account number: "):
    num = input(prompt).strip().upper()
    if num not in accounts:
        raise KeyError(f"Account {num} not found")
    return accounts[num]


def read_amount(prompt="Amount: "):
    return float(input(prompt))


def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show all 6.History 7.Set interest rate 8.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("New account number (format AC123456): ").strip().upper()
                if not BankAccount.is_valid_account_number(num):
                    raise ValueError("Invalid format. Use AC followed by 6 digits")
                if num in accounts:
                    raise ValueError("Account already exists")
                name = input("Holder name: ").strip()
                accounts[num] = BankAccount(num, name, read_amount("Opening balance: "))
                print("Account created.")
            elif ch == "2":
                find().deposit(read_amount())
                print("Deposited.")
            elif ch == "3":
                find().withdraw(read_amount())
                print("Withdrawn.")
            elif ch == "4":
                src = find("From account: ")
                dst = find("To account  : ")
                src.transfer(dst, read_amount())
                print("Transfer successful.")
            elif ch == "5":
                for acc in accounts.values():
                    print(acc)
                print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif ch == "6":
                find().show_history()
            elif ch == "7":
                BankAccount.set_interest_rate(read_amount("New rate %: "))
                print("Interest rate updated.")
            elif ch == "8":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()

# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.5

    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no
        self.holder = holder
        self.__balance = balance
        self.history = [f"Account opened with Rs.{balance}"]
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposited Rs.{amount}")
            print(f"Deposited Rs.{amount}. Balance: Rs.{self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Overdraft Protection: Insufficient funds!")
        elif amount > 0:
            self.__balance -= amount
            self.history.append(f"Withdrew Rs.{amount}")
            print(f"Withdrew Rs.{amount}. Balance: Rs.{self.__balance}")

    def transfer(self, target_acc, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            target_acc.__balance += amount
            self.history.append(f"Transferred Rs.{amount} to {target_acc._acc_no}")
            target_acc.history.append(f"Received Rs.{amount} from {self._acc_no}")
            print("Transfer successful!")
        else:
            print("Transfer failed: Insufficient funds.")

    def show_details(self):
        print(f"Acc: {self._acc_no} | Holder: {self.holder} | Balance: Rs.{self.__balance} | Rate: {BankAccount.interest_rate}%")

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate
        print(f"Bank interest rate updated to {cls.interest_rate}%")

    @staticmethod
    def validate_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Update Rate 6.Details 7.Exit")
    ch = input("Choice: ")
    if ch == '1':
        acc = input("Enter 6-digit Acc No: ")
        if not BankAccount.validate_acc_no(acc):
            print("Invalid account number!")
            continue
        name = input("Holder Name: ")
        bal = float(input("Initial Balance: "))
        accounts[acc] = BankAccount(acc, name, bal)
    elif ch == '2':
        acc = input("Acc No: ")
        if acc in accounts: accounts[acc].deposit(float(input("Amount: ")))
    elif ch == '3':
        acc = input("Acc No: ")
        if acc in accounts: accounts[acc].withdraw(float(input("Amount: ")))
    elif ch == '4':
        a1, a2 = input("From Acc: "), input("To Acc: ")
        if a1 in accounts and a2 in accounts:
            accounts[a1].transfer(accounts[a2], float(input("Amount: ")))
    elif ch == '5':
        BankAccount.update_interest_rate(float(input("New Interest Rate: ")))
    elif ch == '6':
        for a in accounts.values(): a.show_details()
        print("Total Accounts:", BankAccount.total_accounts)
    elif ch == '7':
        break
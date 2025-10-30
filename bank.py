class BankAccount:
    def __init__(self,account_number,balance):
        self.__balance=balance
        self.__account_number=account_number

    def deposit(self,amount):
        if amount > 0:
            self.__balance+=amount
            print(f"Deposit amount: Rs.{amount}.New Balance: Rs.{self.__balance}")
        else:
            print("Deposit amount can't be negative.")

    def withdraw(self,amount):
        if 0<amount <= self.__balance:
            self.__balance-=amount
            print(f"Withdraw amount: Rs.{amount}.New Balance: Rs.{self.__balance}")
        else:
            print("Withdraw amount can't be negative.")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

class SavingsAccount(BankAccount):
    def __init__(self,account_number,balance=0,interest_rate =0.05):
        super().__init__(account_number,balance)
        self.interest_rate=interest_rate

    def calculate_interest (self):
            interest=self.get_balance() * self.interest_rate
            print(f"Interest is Rs.{interest}")
            return interest

class CurrentAccount(BankAccount):
    def __init__(self,account_number,balance=0,min_balance=1000):
        super().__init__(account_number,balance)
        self.min_balance=min_balance

    def withdraw(self,amount):
            if self.get_balance() - amount >= self.min_balance:
                super().withdraw(amount)
            else:
                print("Not enough money")


if __name__=="__main__":
    print("---Savings Account---")
    s1=SavingsAccount("Vid123", 5000,0.04)
    s1.withdraw(1000)
    s1.deposit(2000)
    s1.calculate_interest()

print("\n---Current Account---")
c1=CurrentAccount("CIA123",8000,2000)
c1.withdraw(3000)
c1.withdraw(4000)

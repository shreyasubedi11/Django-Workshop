class BankAccount:
    # def means: you are creating a function.

   #storing variable
    def __init__(self, account_name, account_holder, _balance):
        # This runs automatically when object is created
        self.account_name = account_name
        self.account_holder = account_holder
        self._balance = _balance


#creating the function name withdrawn
    def withdrawn(self, amt): 
        self.__balance -= amt if amt > self.__balance and amt > 0 else None

    def deposit(self, amt):
        self.__balance += amt if amt > 0 else None

    def check__balance(self):
        print(f"current _balance {self.__balance}")

    def __str__(self):
        return "Account name " + self.account_name + " Account holder " + str(self.account_holder)

    def __eq__(self, other):
        return self.account_name == other.account_name


acc1 = BankAccount("justin", 100, 1500)
acc2 = BankAccount("justin", 100, 1500)

print(dir(acc1))
acc1._BankAccount__balance = 10000000
print(acc1._balance)

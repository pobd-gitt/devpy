class Account:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, value):
        self.balance += value
if __name__ == '__main__':
    acc = Account(10)
    acc.deposit(10)


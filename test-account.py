import account
import unittest

class AccountTest(unittest.TestCase):
    def setUp(self):
        self.acc = account.Account(10)
    def test_deposit(self):
        self.assertEqual(self.acc.deposit(10), 10)
    def test_withdraw(self):
        balance = 20
        self.acc.deposit(10)
        self.assertEqual(self.acc.balance, balance)

if __name__ == '__main__':
    unittest.main()
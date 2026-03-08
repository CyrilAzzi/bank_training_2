from bank_training_2 import Bank

bank = Bank()
bank.create_account("Cyril")
bank.create_account("Alice")
bank.create_account("Jacques")
print(bank.accounts)
bank.welcome()
bank.menu()
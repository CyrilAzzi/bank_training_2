class Account: 
    def __init__(self, name, balance = 0, transaction_history = None): 
        self.name = name
        self.balance = balance
        self.transaction_history = transaction_history if transaction_history is not None else []

    def __repr__(self):
        return f"name = {self.name}, balance = {self.balance}"
    
    # Deposit
    def deposit (self, amount): 
        if amount < 0: 
            print("\nDeposit amount must be positive. \n")
        else: 
            self.balance += amount
            self.transaction_history.append(f"Deposit : {amount}")
        return self.balance

    # Withdraw
    def withdraw (self, amount): 
        if amount < 0: 
            print("\nWithdrawal amount must be positive. \n")
            return False
        elif amount > self.balance: 
            print("\nInsufficient funds. \n")
            return False
        else:
            self.balance -= amount
            self.transaction_history.append(f"Withdraw : {amount}")
            return True

    # View Account Balance
    def view_account_balance(self): 
        return self.balance
    
    # View Transaction History
    def view_transaction_history(self):
        return self.transaction_history

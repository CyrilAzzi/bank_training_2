from account import Account

class Bank: 
    def __init__ (self, accounts = None):
        self.accounts = accounts if accounts is not None else []

    def create_account(self, name):
        account = Account(name)
        self.accounts.append(account)
    
    def welcome(self):
        if len(self.accounts) == 0: 
            print("\nNo accounts available. Please create accounts to continue. \n")
            return
        else: 
            self.current_account = self.accounts[0]
            print(f"\nWelcome {self.current_account.name} to Bank #2! \n")
    
    def menu(self):

        if len(self.accounts) == 0: 
            return
        
        while True : 
            print("Select one of the following options:")
            print("1. Deposit Money")
            print("2. Withdraw Money")
            print("3. View Account Balance")
            print("4. View Transaction History")
            print("5. Transfer money")
            print("6. Switch account")
            print("7. Exit\n")
            
            try: 
                option = int(input())
            except ValueError: 
                print("\nPlease enter a valide number.\n")
                continue
            
            #1. Deposit Money
            if option == 1: 
                print("\nEnter deposit amount: ")

                try: 
                    amount = int(input())
                except ValueError: 
                    print("\nPlease enter a valid number.\n")
                    continue
                
                print()
                self.current_account.deposit(amount)
                
            #2. Withdraw Money
            elif option == 2:
                print("\nEnter withdraw amount: ")
                
                try: 
                    amount = int(input())
                except ValueError: 
                    print("\nPlease enter a valid number.\n")
                    continue
                
                print()
                self.current_account.withdraw(amount)

            #3. View Account Balance
            elif option == 3: 
                print(f"\n{self.current_account.name}, your balance is: ${self.current_account.view_account_balance()}\n")

            #4. View Transaction History
            elif option == 4: 
                print(f"\n{self.current_account.name}, here is your transaction history : {self.current_account.view_transaction_history()}\n")

            #5. Transfer Money
            elif option == 5: 

                while True:     
                    print("\nPlease select account to transfer money to: \n")
                    
                    #Display accounts
                    for i in range(len(self.accounts)):
                        print(f"{i+1}. {self.accounts[i].name}")
                    print()

                    try: 
                        send_to_account = int(input())
                    except ValueError: 
                        print("\nPlease enter a valid entry.\n")
                        continue

                    if 1 <= send_to_account <= len(self.accounts):
                        while True: 

                            if self.accounts[send_to_account-1] == self.current_account:
                                print("\nYou cannot transfer money to the same account.\n")  

                            else: 
                                print("\nPlease enter amount to transfer: \n")
                                try: 
                                    amount = int(input())
                                except ValueError: 
                                    print("\nPlease enter a valid entry.\n")
                                    continue
                                if self.current_account.withdraw(amount):
                                    self.accounts[send_to_account-1].deposit(amount)
                                    print(f"\n${amount} transferred to {self.accounts[send_to_account-1].name}.\n")
                            break
                        break
                    else: 
                        print("\nInvalid option. Please choose a valid number.\n")
                
            #6. Switch Account
            elif option == 6:
               while True: 
                    print("\nSelect account: ")

                    #Display accounts
                    for i in range(len(self.accounts)):
                        print(f"{i+1}. {self.accounts[i].name}")
                    print()
    
                    try: 
                        switch_to_account = int(input())
                    except ValueError:
                        print("\nPlease enter a valid number. \n")
                        continue                                                                   # reprend à partir du plus proche While-loop
    
                    if 1 <= switch_to_account <= len(self.accounts): 
                        self.current_account = self.accounts[switch_to_account-1]
                        print(f"\nYou are now in account: {self.current_account.name}\n")
                        break                                                                      # sort du plus proche While-loop
                    else: 
                        print("\n Invalid option. Please choose a valid number.\n")
            
            #7. Exit
            elif option == 7: 
                print(f"\nGoodbye {self.current_account.name}!")
                break

            else:
                print("\nPlease enter a valid option. \n")
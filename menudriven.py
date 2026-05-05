class BankingSystem:
    def __init__(self,balance,amount):
        self.balance=balance
        self.amount=amount
    def check_balance(self):
        print(f"The balance is {self.balance}")
    def deposit_money(self,amount):
        amount=self.balance+self.amount
        print(f"The amount after deposition {amount}")
    def withdraw_money(self,amount):
        amount=self.balance-amount
        print(f"The remaining balance after the withdrawal is {amount}")

        print("1.check balance")
        print("2.Deposit Money")
        print("3.withdraw Money")
        print("4.Exit")
        choice=int(input("Enter the choice: "))
        if choice==1:
            print(self.check_balance)
        

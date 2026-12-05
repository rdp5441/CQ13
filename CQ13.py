#Savings Account Class
class SavingsAccount():
    #Defines the inital class
    def __init__(self, account_id, balance, previous_balance, annual_interest_rate):
        #sets the class Account ID identifier
        self.account_id = account_id
        #sets the class Balance identifier
        self.balance = balance
        #sets the class Previous Balance identifier
        self.previous_balance = previous_balance
        #sets the class Annual Interest Rate identifier
        self.annual_interest_rate = annual_interest_rate

    #Interest Rate Function
    def set_interest_rate(self, updated_interest_rate):
        #Set it to the given interest rate
        self.annual_interest_rate = updated_interest_rate
    #Monthly Interest Rate Function
    def get_monthly_interest_rate(self):
        #retruns the annual interest rate converted into monthly
        return self.annual_interest_rate / 12 / 100
    #Monthly Interest function
    def get_monthly_interest(self):
        #gets the balance and multiplies by monthly interest rate
        return self.balance * self.get_monthly_interest_rate()
    #Balance percent change function
    def get_balance_change_percent(self):
        #Gets the balance change in percentage
        return ((self.balance - self.previous_balance) / self.previous_balance) * 100
    #Withdraw function
    def withdraw(self, amount):
        #if the amount to withdraw is greater then the account balance
        if amount > self.balance:
            #return error message
            print("Insufficient balance!")
        #withdraws ammount
        else:
            self.balance = self.balance - amount

    #Depoist function
    def deposit(self, amount):
        #deposits amount
        self.balance = self.balance + amount

#main function
def main():
    #Account with given account ID, balance, previous balance, and annual interest rate
    account = SavingsAccount(1122, 20000.0, 18500.0, 4.5)

    #operations
    account.withdraw(2500.0)
    account.deposit(3000.0)

    #outputing data from account
    print(f"Account ID: {account.account_id}")
    print(f"Current Balance: {account.balance}")
    print(f"Monthly Interest Rate: {account.get_monthly_interest_rate() * 100}%")
    print(f"Monthly Interest: {account.get_monthly_interest():.2f}")
    print(f"Percentage Change: {account.get_balance_change_percent():.2f}")

#runs main 
if __name__ == "__main__":
    main()
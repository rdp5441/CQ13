The Code has been uploaded as a python file (CQ13.py)

The Code Screenshot has been uploaded as a png file (Code.png)

The Code Output has been uploaded as a png file (Output.png)

Assignment Description:

Question (Class: SavingsAccount)
Design a class named SavingsAccount to represent a bank savings account. The class contains:

Attributes:
account_id (int): identifies the account.
balance (float): the current account balance.
previous_balance (float): the account balance at the start of the previous statement period.
annual_interest_rate (float): the current annual interest rate, stored as a percent (e.g. 4.5 means 4.5%).
A constructor that creates a SavingsAccount with the specified id, initial balance, previous balance, and annual interest rate.
A method named set_interest_rate that changes the value of annual_interest_rate.
A method named get_monthly_interest_rate() that returns the monthly interest rate. The monthly interest rate is the annual interest rate divided by 12. Remember that the annual interest rate is stored as a percent, so you must also divide by 100.
A method named get_monthly_interest() that returns the monthly interest amount, using the formula: balance * monthly interest rate.
A method named get_balance_change_percent() that returns the percentage change from previous_balance to balance.
A method named withdraw that withdraws a specified amount from the account. If the withdrawal amount is greater than the current balance, print "Insufficient balance!" and do not change the balance.
A method named deposit that deposits a specified amount into the account.
In your main() function, write a test program that:

Creates a SavingsAccount object with an account id of 1122, a balance of $20,000, a previous balance of $18,500, and an annual interest rate of 4.5%.
Withdraws $2,500 from the account.
Deposits $3,000 into the account.
Prints the account id, current balance, monthly interest rate, monthly interest, and the percentage change from the previous balance to the current balance.

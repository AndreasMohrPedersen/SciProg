'''Write a program to compute how many months it takes to pay down a loan, that has a fixed monthly 
interest rate, and the borrower makes a fixed monthly payment. The program should ask the 
user for three values: The size of the initial loan, the monthly interest rate in percent, 
and the size of the monthly payment of the borrower. The program should output for each month 
the size of the remaining loan.'''

#inputs 
initial_loan = float(input('Initial_loan: '))
interest_rate = float(input('Interest_rate: '))/100
monthly_payment = float(input('Monthly_payment: '))

loan_value = initial_loan
remaining_loan = []

while loan_value > 0:
    loan_value *= 1+interest_rate
    loan_value -= monthly_payment
    if loan_value<0:
        loan_value = 0
    remaining_loan.append(loan_value)

print(remaining_loan)
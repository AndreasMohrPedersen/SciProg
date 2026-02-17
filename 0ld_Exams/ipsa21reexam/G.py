'''
    BUDGET

    Print a budget overview based on a list of transactions.
 
    Input:  A single line with a list of at most 100 transactions,
            each transaction a pair (value, text) where value is a
            number that is positive for an income and negative for
            an expense. The text is at most 35 characters long.
            Each value has absolute value <= 100_000.
            There is at least one income and one expense.

    Output: A print out of the budget as shown in the example below.
            Each line should be 50 characters long, except for
            the lines 'Income' and 'Expenses'. The budget should
            consist of three parts: Income, Expenses, and Total.
            Total is the sum of all values in the transactions.
            Income and expense tranactions should be ordered by
            decreasing absolute value, and alphabetically if
            several values are equal. 
            In lines with values, the text and value should be
            separated by a sequence of '.', with a SINGLE SPACE
            AT EACH END. Values should be printed with two decimals.

    Example:

      Input:  [(-500.00, 'Insurance'), (-2000.00, 'Food'), (-3500.00, 'Rent'),
               (-150.00, 'Hair cut'), (200.00, 'Loan'), (6000.00, 'Salary')]

      Output: ==================================================
              Income
              --------------------------------------------------
              Salary ................................... 6000.00
              Loan ...................................... 200.00
              ==================================================
              Expenses
              --------------------------------------------------
              Rent .................................... -3500.00
              Food .................................... -2000.00
              Insurance ................................ -500.00
              Hair cut ................................. -150.00
              ==================================================
              Total ...................................... 50.00
              ==================================================

    Note: The below code already handles reading the input.
'''
def budget(transactions):
    expenses = [transaction for transaction in transactions if transaction[0]<0]
    income =  [transaction for transaction in transactions if transaction[0]>0]
    total = sum(transaction[0] for transaction in transactions)
    # print(type(total))
    
    print('='*50)
    print('Income')
    print('-'*50)
    for incomes in sorted(income, key=lambda x:(-x[0], x[1])):
        print(f'{incomes[1]} {'.'*(50-len(incomes[1])-len(str(int(incomes[0])))-5)} {incomes[0]:.2f}')
    print('='*50)
    print('Expenses')
    print('-'*50)
    for expense in sorted(expenses, key=lambda x:(x[0], x[1])):
        print(f'{expense[1]} {'.'*(50-len(expense[1])-len(str(int(expense[0])))-5)} {expense[0]:.2f}')
    print('='*50)
    print(f'Total {'.'*(50-len('Total')-len(str(int(total)))-5)} {total:.2f}')
    print('='*50)

budget(eval(input()))

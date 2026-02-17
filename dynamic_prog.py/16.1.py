r'''
A simple greedy strategy to construct a list of coins for a given value, is to repeatedly take the coin with 
largest value until the remaining value is less that the value of the largest coin. Then repeatedly take the 
second largest valued coin as long as possible, etc. For some set of coins this strategy is guaranteed to always 
find an optimal solution, like for the above tuple coins. But in general this strategy will not always find the 
optimal strategy, e.g. for the value 14 and possible coins (1, 7, 10), the greedy strategy will find the 
solution 10 + 1 + 1 + 1 + 1, whereas an optimal solution using the fewest coins is 7 + 7.

a. Implement a function change_greedy(value, coins) that implements the greedy change strategy, and returns 
a list of integers, each integer in coins, and with sum equal to value.

Example. change_greedy(35, (1, 7, 10)) should return [10, 10, 10, 1, 1, 1, 1, 1].

b. Implement a recursive function number_of_coins(value, coins) that returns the number of coins in an optimal solution. 
The function can implement the following recursive expression:

If value = 0: number_of_coins(value, coins) = 0
If value > 0: number_of_coins(value, coins) = 1 + mincoin in coins where coin ≤ value number_of_coins(value - coin, coins)
To speed up your computation use memoization, e.g. using the decorator @memoized (without memoization, the second example 
below will run for a very very long time).

Example. number_of_coins(35, (1, 7, 10)) should return 5, and number_of_coins(100, (1, 2)) should return 50.


c. Implement a recursive function change(value, coins) that returns an optimal solution, i.e. a list of integers, 
each integer in coins and where the sum equals value. One approach could be to modify your function 
number_of_coins appropriately to return a list of coins instead of a number.

Example. change(35, (1, 7, 10)) could return the list [1, 7, 7, 10, 10].

'''
def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper
## a ##
def change_greedy(value, coins):
    total=value
    greedy_list = []
    sorted_coins = sorted(coins, key=lambda x:[-x])
    for coin in sorted_coins:
        while coin <= total:
            total-=coin
            greedy_list.append(coin)
            if total==0:
                return greedy_list

print(change_greedy(35, (1, 7, 10)))

## b ##
@memoize
def number_of_coins(value, coins):
    if value==0:
        return 0
    
    return 1 + min(number_of_coins(value-coin, coins) for coin in coins if coin<=value)

print(number_of_coins(35, (1, 7, 10)))
print(number_of_coins(100, (1, 2)))

## c ##
def change(value, coins):
    if value==0:
        return []
    return min([[coin]+change(value-coin, coins) for coin in coins if coin<=value] , key=len)
    
print(change(35, (1, 7, 10)))
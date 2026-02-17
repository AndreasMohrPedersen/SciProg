r'''
Fibonacci generator: Make a generator fib(n) to generate the first n Fibonacci numbers. Your solution should use the yield keyword.

> print(list(fib(10)))
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
> print(sum(fib(100)))
927372692193078999175


Fibonacci iterator: Create an iterable class Fibonacci with methods __init__ and __iter__ and an iterator 
class FibonacciIterator with methods __init__ and __next__. The object creation Fibonacci(n) should 
create an iterable object for the first n Fibonacci numbers, and the __iter__ method should return 
an instance of FibonacciIterator. In the class FibonacciIterator implement the method __next__, 
that either returns the next Fibonacci number or raises a StopIteration exception.

> f = Fibonacci(5)
> type(f)
<class '__main__.Fibonacci'>
> it = iter(f)
> type(it)
<class '__main__.FibonacciIterator'>
> next(it)
1
> next(it)
1
> next(it)
2
> next(it)
3
> next(it)
5
> next(it)
StopIteration
> for _ in range(3):
      for x in f:
          print(x, end=' ')
1 1 2 3 5 1 1 2 3 5 1 1 2 3 5
'''
## a ##
def fib(n):
    last = 1
    lastlast = 0
    for i in range(n-1):
        nextnum=lastlast + last
        yield nextnum
        lastlast, last= last, nextnum
# print(list(fib(10)))
# print(sum(fib(100)))

## b ##
class Fibonacci:
    def __init__(self, n):
        self.n = n
        
    def __iter__(self):
        return Fibonacci_iterator(self)
    
class Fibonacci_iterator:
    def __init__(self, n):
        self.n = n
        # self.current= 0
        self.current=1
        self.last = 0
        
    def __next__(self):
    ## prints current instead of last but both solutions correct ##
        # if self.last == self.n.n:
        #     raise StopIteration
        # value = self.current
        # self.last, self.current = self.current, self.last+self.current
        # return value
        if self.last == self.n.n:
            raise StopIteration
        self.last, self.current = self.current, self.last+self.current
        return self.last
    
    def __iter__(self):
        return self
                
f = Fibonacci(5)
it = iter(f)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# next(it)
for _ in range(3):
      for x in f:
          print(x, end=' ')
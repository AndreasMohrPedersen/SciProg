"""A polynomial poly(x) = ck·xk + ck-1·x k-1 + ··· + c1·x1 + c0·x0 can be represented 
by a tuple (c0, c1, ..., ck), e.g. the polynomial 3·x3 - 2·x2 + 0·x + 5 can be represented 
by a tuple (5, 0, -2, 3).

Use list comprehension, enumerate and sum to evaluate a polynomial given by its 
coefficients. E.g. for x = 7 and coefficients (5, 0, -2, 3) your code should compute 
the value 936."""
x = 7
cs = [5,0,-2,3]
poly = sum([c*x**k for k,c in (enumerate(cs)) ])
print(poly)
import numpy as np
from scipy.optimize import root_scalar

#the first input to func must be x to solve for
def eq_to_solve(x, a, b):
    y = a**x + b * x - 5
    return y
a = 5.0
b = 10.0

#here args order matter, needs to match the function signature (a, b)
#the bracket uses a certain range between the bracket
results = root_scalar(eq_to_solve, args=(a, b), bracket=[0, 10])

#this assigns the results to x then prints out  the value 
x = results.root
print(x)
"""
The Fibonacci sequence is an infinite series of numbers in 
which each number is the sum of the two preceding ones, 
typically starting with 0 and 1. 
This yields the sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144
"""
# write a recursive funciton that will print out the first x number of values in
# the fibonacci sequence
# eg. fibonacci(8) will print (or return as a list)
# 0, 1, 1, 2, 3, 5, 8, 13

def fibonacci(n, a=0, b=1):
    if n > 0:
        print(a, end=" ")
        fibonacci(n - 1, b, a + b)

fibonacci(8)
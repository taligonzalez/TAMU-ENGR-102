# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Sum Squares Lab 10.15
# Date: 22 10 2023
#
#
#
#

from time import time
from math import *

def list_nums(n):
    '''chatgpt solution'''
    square = int(sqrt(n))
    print(square)
    last_digit = n - (square ** 2)
    print(last_digit)
    for a in range(0, square + 1):
        for b in range(a, square + 1):
            for c in range(b, square + 1):
                for d in range(c, square + 1):
                    if a**2 + b**2 + c**2 + d**2 == n:
                        return [a, b, c, d]
                    
                    
# how to measure how long your function takes to run:
t1 = time() # get start time
print(list_nums(99)) # run function
t2 = time() # get end time
print(f"This took {t2-t1} seconds") # print result
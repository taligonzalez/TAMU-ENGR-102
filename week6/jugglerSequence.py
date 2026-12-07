# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Juggler Sequence Lab 6.15
# Date: 24 9 2023
#
#
#
#
'''
#Step 1: take inputs

num = int(input("Enter a positive integer: "))
count = 0

#Step 2: if input is one
print(f"The Juggler sequence starting at {num} is:")
if num == 1:
    print(end="")
else:
    print(num, end=", ")

#Step 3: while loop
#Make 2 if statements: one for even and one for odd
while num != 1:
    if num % 2 == 1:
        num = num ** (3/2)
        num = int(num)
        print(num, end=", ")
        count += 1

    if num % 2 == 0:
        num = num ** (1/2)
        num = int(num)
        if num != 1:
            print(num, end= ", ")
        count += 1


#Step 4: break at 1
if num == 1:
    print(1)
    print(f"It took {count} iterations to reach 1")
    
    
'''    
    
#si session

# Step 1: Inputs
n = int(input("Enter a positive integer: "))

from math import *

numIterations = 0

if(n < 1):
    print("invaild input")
else:
    
    print(f'The Juggler sequence starting at {n} is: ')
    
    while(n != 1):
        numIterations += 1
        print(n, end=", ")
        if(n % 2 == 0):
            n = n ** (3/2)
        else:
            n = n ** (1/2)
        n = int(n)
    
    if(n == 1):
        print(1)
        print(f"It took {numIterations} to reach 1")
      


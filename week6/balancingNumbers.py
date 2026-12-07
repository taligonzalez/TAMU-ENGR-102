# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Balancing Numbers Lab 6.16
# Date: 24 9 2023
#
#
# 
#

#Step 1: take input

num = int(input('Enter a value for n: '))
#num = 35

#Step 2: add up all numbers on left side

lhs = 0

for i in range(0, num):
    lhs += i
    
#print(lhs) #check lhs

#Step 2: while loop to find the right side

rhs = (num + 1)
rhscount = (num + 1)
rcount = 0

while rhs <= lhs:
    if rhscount == lhs:
        rcount += 1
        break
    rcount += 1
    rhs += 1
    rhscount += rhs
    

#Answer

if lhs == rhscount:
    print(f'{num} is a balancing number with r={rcount}')
else:
    print(f'{num} is not a balancing number')



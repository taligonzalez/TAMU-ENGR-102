# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Largest Number Lab 4.16
# Date: 12 9 2023
#
#
#
#

num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))
num3 = float(input("Enter number 3: "))

if(num1 > num2):
    numfirst = num1
    if(numfirst > num3):
        print(f'The largest number is {numfirst:.1f}')
    else:
        print(f'The largest number is {num3:.1f}')

else:
    numfirst = num2
    if(numfirst > num3):
        print(f'The largest number is {numfirst:.1f}')
    else:
        print(f'The largest number is {num3:.1f}')

    

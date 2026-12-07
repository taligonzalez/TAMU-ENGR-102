# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Tau Challenge Lab 3.19
# Date: 4 9 2023
#
#
# 
#
from math import *

user_input = int(input("Please enter the number of digits of precision for tau: "))

#not working
#print(f'The value of tau to {user_input} digits is: ','{:.tauf}'.format(user_input))
print(f'The value of tau to {user_input} digits is: {tau:.{user_input}f}')



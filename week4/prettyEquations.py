# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Pretty Equations Lab 4D Team
# Date: 13 09 2023
#
#
#
#

#inputs
a = int(input('Please enter the coefficient A: '))
b = int(input('Please enter the coefficient B: '))
c = int(input('Please enter the coefficient C: '))

axsquared = 0
bx = 0
num_c = 0
sign_a = ""
sign_b = ""
sign_c = ""

# Goal: Printing each part of the equation in pieces.
# ax^2, bx, c, and the signs in between will have their own variables to be printed

#sign changes
if(a <= -1):
    sign_a = "-"
    
if(b >= 1):
    sign_b = "+"
elif(b <= -1):
    sign_b = "-"
else:
    sign_b = ""
    
if(c >= 1):
    sign_c = "+"
elif(c <= -1):
    sign_c = "-"
else:
    sign_c = ""
    

# ax^2

from math import *

if(a > 1):
    axsquared = a
elif(a < -1):
    axsquared = abs(a)
else:
    axsquared = 0
  

# bx

if(b > 1):
    bx = b
elif(b < -1):
    bx = abs(b)
else:
    bx = 0


# c
if(c > 1):
    num_c = c
elif(c < -1):
    num_c = abs(c)
else:
    num_c = 0


#all negatives
if (a < -1 and b < -1 and c < -1):
    print(f'The quadratic equation is {sign_a} {axsquared}x^2 {sign_b} {bx}x {sign_c} {num_c} = 0')
#ax greater than one
elif((a > 1 and b > 1 and c > 1) or (a > 1 and b < 1 and c < 1) or (a > 1 and b > 1 and c < 1) or (a > 1 and b < 1 and c > 1)):
    print(f'The quadratic equation is {axsquared}x^2 {sign_b} {bx}x {sign_c} {num_c} = 0')
#ax equal to one
elif((a == 1 and b > 1 and c > 1) or (a == 1 and b < 1 and c < 1) or (a == 1 and b > 1 and c < 1) or (a == 1 and b < 1 and c > 1)):
    print(f'The quadratic equation is x^2 {sign_b} {bx}x {sign_c} {num_c} = 0')
#ax equal to zero and bx positive
elif((a == 0 and b > 1 and c > 1) or (a == 0 and b > 1 and c < 1)):
    print(f'The quadratic equation is {bx}x {sign_c} {num_c} = 0')
elif((a == 0 and b < 1 and c < 1) or (a == 0 and b < 1 and c > 1)):
    print(f'The quadratic equation is {sign_b} {bx}x {sign_c} {num_c} = 0')



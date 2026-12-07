# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Pretty Equation Lab 4C- Team
# Date: 13 09 2023
#
#
#
#


a = int(input('Please enter the coefficient A: '))
b = int(input('Please enter the coefficient B: '))
c = int(input('Please enter the coefficient C: '))

from math import *

#ax change
if a > 1:
    print(f'The quadratic equation is {a}x^2 ', end= "")
elif a == 1:
    print(f'The quadratic equation is x^2 ', end= "")
elif a ==0:
    print(f'The quadratic equation is ', end= "")
elif a == -1:
    print(f'The quadratic equation is - x^2 ', end= "")
else:
    print(f'The quadratic equation is - {abs(a)}x^2 ', end= "")
    

#bx change
if b > 1 and a == 0:
    print(f'{b}x ', end= "")
elif b > 1:
    print(f'+ {b}x ', end= "")
elif b == 1 and a == 0:
    print(f'x ', end= "")
elif b == 1:
    print(f'+ x ', end= "")
elif b == 0:
    print('', end= "")
elif b == -1:
    print(f'- x ', end= "")
else:
    print(f'- {abs(b)}x ', end="")

#c change

if c > 1 and b == 0:
    print(f'{c} = 0', end= "")
elif c > 1:
    print(f'+ {c} = 0')
elif b == 1 and a == 0:
    print(f'{c} = 0', end= "")
elif c == 1:
    print(f'+ {c} = 0')
elif c == 0:
    print('= 0')
elif c == -1:
    print(f'- {c} = 0')
else:
    print(f'- {abs(c)} = 0')




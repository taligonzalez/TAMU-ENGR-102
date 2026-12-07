# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Calculate Roots Lab 4.19
# Date: 12 9 2023
#
#
#
#

a = float(input('Please enter the coefficient A: '))
b = float(input('Please enter the coefficient B: '))
c = float(input('Please enter the coefficient C: '))


from math import *

if(a == 0 and b == 0 and c != 0):
    print("You entered an invalid combination of coefficients!")
    
elif(a == 0 and b != 0 and c != 0):
    print(f'The root is x = {(-c / b):.1f}')
    
else:
    #outside is global scope
    x1 = 0
    y1 = 0

#discriminant sqrt(b^2 - 4ac)
# > 0 2 real sol
# = 0 1 real sol
# < 0 2 nonreal sol

from math import *

discriminant = (b ** 2) - (4 * a * c)

if(discriminant > 0):
    #solve for x
    x1 = (-b + sqrt(discriminant)) / (2 * a)
    x2 = (-b - sqrt(discriminant)) / (2 * a)
    print(f'The roots are x = {x1:.1f} and x = {x2:.1f}')
    
elif(discriminant == 0):
    x1 = -b / (2 * a)
    print(f'The root is x = {x1:.1f}')
    
else:
    discriminant = -(discriminant) #turning it negative to take out the i
    root = sqrt(discriminant) / (2 * a)
    firstpart = -b / (2 * a)
    
    if(firstpart == 0):
        x1 = f'+ {root:.1f}'
        x2 = f'- {root:.1f}'
    else:
        x1 = firstpart + root
        x2 = firstpart - root
        
        
        x1 = f'{firstpart:.1f} + {root:.1f}i'
        x2 = f'{firstpart:.1f} - {root:.1f}i'
        print(f'The roots are x = {x1} and x = {x2}')


    
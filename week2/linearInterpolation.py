# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Natalie Gonzalez
#        Yarely Castillo
#        Mirella Rodriguez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Linear Interpolation Lab 2A- Team
# Date: 28 8 2023
#
#
#
#

#Part 1
import math
x1 = 10.0
y1 = 2027.0
x2= 55.0
y2= 23027.0
x0=25.0
m= (y2 - y1) / (x2 - x1)
y0= m * (x0 - x1) + y1
print("Part 1:")
print(f'For t = 25 minutes, the position p = {y0} kilometers')

#Part2
x0 = 300
y0= ((y2 - y1)/ (x2 - x1)) * (x0 - x1) + y1
circ= 2 * math.pi * 6745
distHouston = y0 % circ
print("Part 2:")
print(f'For t = 300 minutes, the position p = {distHouston} kilometers')



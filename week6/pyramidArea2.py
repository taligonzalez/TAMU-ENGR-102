# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section:      517
# Assignment: Pyramid Area Lab 6.12- Team
# Date: 27 09 2023
#
#
#
#

sidelen = float(input("Enter the side length in meters: "))
layers = int(input("Enter the number of layers: "))
 
from math import *

#a1
tri = (sqrt(3)/4) * (sidelen ** 2)
sqr = sidelen ** 2


# a1 (n -1) + d

#tri + (layers - 1) * (2)
totaltri = (layers/2) * ((2 * 1) + (layers - 1) * 2)
totaltri *= tri

#totaltri = ((tri + (tri * layers)))/2

#((3 * sqr) + (layers - 1) * (3))

totalsqr = (layers/2) * ((2 * 3) + ((layers - 1) * 3))
totalsqr *= sqr

total_area = totalsqr + totaltri

print(f'You need {total_area:.2f} m^2 of gold foil to cover the pyramid')



# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Pyramid Area 1 Lab 6.11- Team
# Date: 27 09 2023
#
#
#
#

from math import *
#inputs
sidelen = float(input("Enter the side length in meters: "))
layers = int(input("Enter the number of layers: "))
#sidelen = 0.5
#layers = 2

#areas
tri = (sqrt(3)/4) * (sidelen ** 2)
sqr = sidelen ** 2

#a1
total_area = tri + (3 * sqr)

prev_area = tri

# ((i ** 2) * tri) is the perfect squares. Each row has a perfect square number of triangles
#(3 * i) is the increment of squares for each row
if layers > 1:
    for i in range(2, (layers + 1)):
        total_area = total_area + (((i ** 2)* tri) - prev_area) + ((3 * i) * sqr) 
        prev_area = (i ** 2) * tri
        
print(total_area)
        
print(f'You need {total_area:.2f} m^2 of gold foil to cover the pyramid')
        


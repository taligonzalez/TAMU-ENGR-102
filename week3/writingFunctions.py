# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Writing Functions Lab 3.18
# Date: 4 9 2023
#
#
#
#

#input: side length
#output: area of given shape

#triange sqrt(3) / 4 times a^2
#square s **2
#pentagon 1/4 (sqrt(5(5 +2 sqrt(5)) * a**2))
#dodegaon 3(2 +root 3)s**2


sidelen = float(input("Please enter the side length: "))

from math import *

def triangle (sidelen):
    areatri = (sqrt(3)/4) * (sidelen ** 2)
    print(f'A triangle with side {sidelen:.2f} has area {areatri:.3f}')
    
triangle(sidelen)

def square (sidelen):
    areasquare = sidelen ** 2
    print(f'A square with side {sidelen:.2f} has area {areasquare:.3f}')

square(sidelen)
    
#this is wrong
def pentagon (sidelen):
    parttwo = 5 + (2 * sqrt(5))
    root = sqrt(5 * parttwo)
    areapent = 0.25 * root * (sidelen ** 2)
    print(f'A pentagon with side {sidelen:.2f} has area {areapent:.3f}')
    
pentagon(sidelen)
    
def dodecagon (sidelen):
    areadode = 3 * (2 + sqrt(3)) * (sidelen ** 2)
    print(f'A dodecagon with side {sidelen:.2f} has area {areadode:.3f}')
    
dodecagon(sidelen)
    


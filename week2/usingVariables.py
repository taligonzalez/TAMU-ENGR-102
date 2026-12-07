# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Using Variables Zybooks Lab 2.9
# Date: 28 8 2023
#
#
#
#

#Part A
mass = 27 #kg
accel = 1.5 #m/s^2
force = mass * accel 
print("Force is ", force, " N")


#Part B
from math import *
trigpart = (2 * sin(radians(35)))
crystal= 0.025 #nm
print("Wavelength is ", crystal * trigpart, " nm")

#Part C
exp= 5 /3.8
secondnum= 0.5 ** exp
initial = 27 #g
print("Radon-222 left is ", initial * secondnum, " g")

#Part D
pressure= 5 #mols
idealgas= 8.314 #m^3Pa/K * mol
temp = 415 # (K) Kelvin 
nrt = pressure * idealgas * temp
volume = 0.27
nrt = nrt / volume
#convert Pa to kPa
kiloconvert= 10 ** -3
print("Pressure is ", nrt * kiloconvert, " kPa")



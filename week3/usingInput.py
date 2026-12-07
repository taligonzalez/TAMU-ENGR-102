# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Using Input Zybooks Lab 3.17
# Date: 3 9 2023
#
#
#
#
print("This program calculates the applied force given mass and acceleration")
mass = float(input("Please enter the mass (kg): "))
accel = float(input("Please enter the acceleration(m/s^2): "))
force = mass * accel
print(f'Force is {force:.1f} N')

print()

from math import *
print("This program calculates the wavelength given distance and angle")
dist = float(input("Please enter the distance (nm): "))
angle = int(input("Please enter the angle (degrees): "))
trigpart = 2 * sin(radians(angle))
wavelength = dist * trigpart
print(f'Wavelength is {wavelength:.4f} nm')

print()

print('This program calculates how much Radon-222 is left given time and initial amount')
days = float(input('Please enter the time (days): '))
initial = float(input('Please enter the initial amount (g): '))
exp = days / 3.8
secondnum = 0.5 ** exp
radonleft = initial * secondnum
print(f'Radon-222 left is {radonleft:.2f} g')

print()

print("This program calculates the pressure given moles, volume, and temperature")
moles = float(input("Please enter the number of moles: "))
vol = float(input('Please enter the volume (m^3): '))
temp = float(input('Please enter the temperature (K): '))
nrt = moles * 8.314 * temp
nrt = nrt / vol
#convert to kiloPascals
nrt = nrt * (10 ** -3)
print(f'Pressure is {nrt:.0f} kPa')



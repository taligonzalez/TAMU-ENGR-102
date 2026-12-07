# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Round Off Error Lab 4.17
# Date: 12 9 2023
#
#
# 
#

############ Part A ############
a = 1 / 7
print(f'a = {a}')
b = a * 7
print(f'b = a * 7 = {b}')

#For this part, my b already equals 1.0.

c = 2 * a
d = 5 * a
f = c + d
print(f'f = 2 * a + 5 * a = {f}')

#For this part, my f is 0.9999.... and it should round to 1

from math import *

x = sqrt(1 / 3)
print(f'x = {x}')
y = x * x * 3
print(f'y = x * x * 3 = {y}')
z = x * 3 * x
print(f'z = x * 3 * x = {z}')

#For this part, my z is 0.9999.... and it should round to 1

############ Part B ############

TOL = 1e-10

if(abs(b-f) < TOL):
    print(f'b and f are equal within tolerance of {TOL}')
else:
    print(f'b and f are NOT equal within tolerance of {TOL}')
    
if(abs(y-z) < TOL):
    print(f'y and z are equal within tolerance of {TOL}')
else:
    print(f'y5 and z are NOT equal within tolerance of {TOL}')
    
############ Part C ############

m = 0.1
print(f'm = {m}')
n = 3 * m
print(f'n = 3 * m = 0.3 {n==0.3}')
p = 7 * m
print(f'p = 7 * m = 0.7 {p==0.7}')
q = n + p
print(f'q = n + p = 1 {q==1}')



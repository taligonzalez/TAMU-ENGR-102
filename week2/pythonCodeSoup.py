# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Python Code Soup Zybooks Lab 2.11
# Date: 28 8 2023
#
#
#
#

# 5 print z statements

#print 1
z = 0
x = 1
z += x
print(z)

#print 27
x = 1
x += 1
x += 1
x += 1
x += 1
x += 1
z += x
y = 10
x = 1 
x += 1
y *= x
z += y
print(z)

#print 102
x = 1
y = 10
z = 0
x += 1
z += x
x = y
y *= x
z += y
print(z)


#print 10^12
x = 1
y = 10
z = 0
x = y     #x = 10
y *= x    #y = y * x
y *= x
y *= x
y *= x
y *= x
y *= x
y *= x
y *= x
y *= x
y *= x
y *= x
z += y
print(z)

#print 8675
x = 1
y = 10
z = 0

# break it down to digits
#5
x += 1
x += 1
x += 1
x += 1
z += x
#70
x = 1
x += 1
x += 1
x += 1
x += 1
x += 1
x += 1
y = 10
y *= x
z += y
#600
x = 1
x += 1
x += 1
x += 1
x += 1
x += 1
y = 10
y *= x
x = y
y = 10
y *= x
z += y
#8000
x = 1
x += 1
x += 1
x += 1
x += 1
x += 1
x += 1
x += 1
y = 10
y *= x
x = y
y = 10
y *= x
x = y
y = 10
y *= x
z += y
print(z)



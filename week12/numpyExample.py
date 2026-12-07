# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Lab 12.12- Team
# Date: 15 10 2023
#

#
# YOUR CODE HERE
#

# As a team, we have gone through all required sections of the
# tutorial, and each team member understands the material

import numpy as np
import matplotlib.pyplot as plt

A = np.arange(12).reshape(3,4)
B = np.arange(8).reshape(4,2)
C = np.arange(6).reshape(2,3)

print("A = ", A)
print()
print("B = ", B)
print()
print("C = ", C)
print()

D = A @ B @ C

print("D = ", D)
print()

print("D^T = ", D.T)
print()

print("E = ", np.sqrt(D) / 2)
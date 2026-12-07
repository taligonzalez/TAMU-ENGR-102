# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Pretty Plot Lab 12
# Date: 6 11 2023
#
#
#
#

import numpy as np
import matplotlib.pyplot as plt


plt.figure()

point = np.array([[0], [1]])
original_array = np.array([[1.02, 0.095],[-0.095, 1.02]])

#print(point)
#print(original_array)

xpoints = []
ypoints = []

for i in range(250):
    xpoints.append(point[0])
    ypoints.append(point[1])
    #np.append(main list, the thing you append)
    point = np.matmul(original_array, point)
    #print(point)

plt.plot(xpoints, ypoints, "m")
plt.xlabel("x-points")
plt.ylabel("y-points")
plt.title("Wave Drawing", fontsize = 20)

#print(xpoints)
#print()
#print(ypoints)

#plt.savefig('pretty_plot.png')
plt.show()



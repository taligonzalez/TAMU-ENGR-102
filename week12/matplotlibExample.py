# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-417,516-517
# Assignment: Lab 12.12
# Date: 15 10 2023
#
#
#
#

# As a team, we have gone through all required sections of the
# tutorial, and each team member understands the material

import numpy as np
import matplotlib.pyplot as plt

#Plot 1: Parabolas

x = np.arange(-2.0, 2.0, 0.1)
y = np.arange(0.0, 0.5, 0.1)

y_vals = []
other_y_vals = []

for i in x:
    y_eq = (1/(4*2)) * (i**2)
    y_eq2 = (1/(4*6)) * (i**2)
    y_vals.append(y_eq)
    other_y_vals.append(y_eq2)

    
plt.figure()
#how do i smoothen a parabola???
plt.title('Parabola Plot With Varing Focal Length', fontsize = 15)
plt.xlabel('x', fontsize = 12)
plt.ylabel('y', fontsize = 12)

plt.plot(x, y_vals, 'r', label = 'f = 2')
plt.plot(x, other_y_vals, 'b', label = 'f = 6')

plt.legend(loc = 'lower left')

#plt.savefig('parabolas.png')
plt.show()


#Plot 2: cubic star graph

plt.figure()
plt.title('Plot of cubic polynomial', fontsize =  20)
plt.xlabel('x values', fontsize = 12)
plt.ylabel('y values', fontsize = 12)

x_cubic = np.arange(-4.0, 4.0, 0.1)
y_cubic = (2 * (x_cubic) ** 3) + (3* (x_cubic) ** 2) - (11 * x_cubic) - 6

plt.plot(x_cubic, y_cubic, '*', color = 'gold')

#plt.savefig('cubic_star.png')
plt.show()



#Plot 3: sin(x) and cos(x) waves

plt.figure()
ax = plt.subplot(211)
plt.xlabel('x', fontsize = 12)
plt.title('Plot of cos(x) and sin(x)', fontsize = 20)

plt.grid()
plt.ylabel('y = cos(x)', fontsize = 12)

x_3cos = np.arange(-6.0, 6.0, 0.01)
y_3cos = np.cos(x_3cos)

plt.plot(x_3cos,y_3cos, 'r', label = 'y = cos(x)')
plt.legend(loc = 'lower right')


ax2 = plt.subplot(212)

plt.grid()
plt.ylabel('y = sin(x)', fontsize = 12)

x_3sin = np.arange(-6.0, 6.0, 0.01)
y_3sin = np.sin(x_3sin)

plt.plot(x_3sin,y_3sin, 'b', label = 'y = sin(x)')
plt.legend(loc = 'upper right')

#plt.savefig('sin_cos.png')
plt.show()



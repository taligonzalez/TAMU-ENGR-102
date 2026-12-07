# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Natalie Gonzalez
#        Yarely Castillo
#        Mirella Rodriguez
#        Maria Montemayor
# Section: 416-516, 417-517 
# Assignment: Still More Linear Interpolation Lab 3A- Team
# Date: 11 9 2023
#
#
#
#

#(time, position)

# (t1, x1)  (t1, y1) (t1, z1)
t1 = float(input("Enter time 1: "))
x1 = float(input("Enter the x position of the object at time 1: "))
y1 = float(input("Enter the y position of the object at time 1: "))
z1 = float(input("Enter the z position of the object at time 1: "))

# (t2, x2)  (t2, y2) (t2, z2)
t2 = float(input("Enter time 2: "))
x2 = float(input("Enter the x position of the object at time 2: "))
y2 = float(input("Enter the y position of the object at time 2: "))
z2 = float(input("Enter the z position of the object at time 2: "))

#slopes
bottom = t2 - t1
slopex = (x2 - x1) / bottom
slopey = (y2 - y1) / bottom
slopez = (z2 - z1) / bottom


#timepoints
#using the mid-point formula
midtime = (t2 + t1) / 2
firsttime = (midtime + t1) / 2
thirdtime = (t2 + midtime) / 2


#final answers

#first answer
xanswer1 = slopex * (t1 - t1) + x1
yanswer1 = slopey * (t1 - t1) + y1
zanswer1 = slopez * (t1 - t1) + z1

#second answer
xanswer2 = slopex * (firsttime - t1) + x1
yanswer2 = slopey * (firsttime- t1) + y1
zanswer2 = slopez * (firsttime - t1) + z1

#third answer
xanswer3 = slopex * (midtime - t1) + x1
yanswer3 = slopey * (midtime- t1) + y1
zanswer3 = slopez * (midtime - t1) + z1

#fourth answer
xanswer4 = slopex * (thirdtime - t1) + x1
yanswer4 = slopey * (thirdtime- t1) + y1
zanswer4 = slopez * (thirdtime - t1) + z1

#fifth answer
xanswer5 = slopex * (t2 - t1) + x1
yanswer5 = slopey * (t2 - t1) + y1
zanswer5 = slopez * (t2 - t1) + z1

#equations
print(f'At time {t1:.2f} seconds the object is at ({xanswer1:.3f}, {yanswer1:.3f}, {zanswer1:.3f})')
print(f'At time {firsttime:.2f} seconds the object is at ({xanswer2:.3f}, {yanswer2:.3f}, {zanswer2:.3f})')
print(f'At time {midtime:.2f} seconds the object is at ({xanswer3:.3f}, {yanswer3:.3f}, {zanswer3:.3f})')
print(f'At time {thirdtime:.2f} seconds the object is at ({xanswer4:.3f}, {yanswer4:.3f}, {zanswer4:.3f})')
print(f'At time {t2:.2f} seconds the object is at ({xanswer5:.3f}, {yanswer5:.3f}, {zanswer5:.3f})')
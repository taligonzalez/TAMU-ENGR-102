# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Howdy Whoop Lab 6.13
# Date: 24 9 2023
#
#
# YOUR CODE HERE (??)
#

#si notes:
    #only while loops need i established as a variable
    #i = 0
    #while(i <= 100):
        #print(i)
        #i += 1

div1 = int(input('Enter an integer: '))
div2 = int(input('Enter another integer: '))
 


for i in range(1, 101):
    if (i % div1 == 0) and (i % div2 == 0):
        print("Howdy Whoop")
    elif (i % div2 == 0):
        print("Whoop")
    elif(i % div1 == 0):
        print("Howdy")
    else:
        print(i)
    
        

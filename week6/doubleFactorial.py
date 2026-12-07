# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Double Factorial Lab 6.14
# Date: 24 9 2023
#
#
#
#

#posnum = int(input("enter a number: "))

#write if statements to separate 0 and 1, even, and odd numbers
#add a count
#multiply all the numbers and store it in count

def doublefactorial(num1):

    answer = 1

    for i in range(num1, 0, -2):
        answer *= i
    
    return(answer)



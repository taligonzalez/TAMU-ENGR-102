# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: ABCD Permutations
# Date: 2 10 2023
#
#
#
#


for first in "ABCD":
    for second in "ABCD":
        if second != first:
            for third in "ABCD":
                if third != first and third != second:
                    for fourth in "ABCD":
                        if fourth != first and fourth != second and fourth != third:
                            print(first + second + third + fourth)



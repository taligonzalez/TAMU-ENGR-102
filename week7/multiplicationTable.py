# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Multiplication Table Canvas
# Date: 2 10 2023
#
#
#
#

print("       1  2  3  4  5  6  7  8  9  10")
print("   +--------------------------------")

for row in range(1, 11):
    if row < 10:
        print(" ", end = "")
    print(row, "| ", end = "  ")
    for column in range(1, 11):
        product = row * column
        if product < 100:
            print(end = "")
        if product < 10:
            print(end = " ")
        print(product, end = " ")
    print()



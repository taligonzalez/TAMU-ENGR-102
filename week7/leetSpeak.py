# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Leet Speak 7.26
# Date: 1 10 2023
#
#
# 
#

#Step 1: take input from user
text = input("Enter some text: ")

words = text.split()

#Step 2: create dictionary for leetcode conversions
leetcode = {
    "a" : 4,
    "e" : 3,
    "o" : 0,
    "s" : 5,
    "t" : 7
    }

#Step 3: convert given letters to leet code

final = ''

for word in text:
    for letter in word:
        if letter not in "aeost": #a string is a list of words
            final += letter
        if letter in "aeost":
            if letter in "a":
                final += str(leetcode.get("a"))
            if letter in "e":
                final += str(leetcode.get("e"))
            if letter in "o":
                final += str(leetcode.get("o"))
            if letter in "s":
                final += str(leetcode.get("s"))
            if letter in "t":
                final += str(leetcode.get("t"))
           
        
print(f'In leet speak, "{text}"  is: {final}')



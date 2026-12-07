# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Pig Latin 7.25
# Date: 1 10 2023
#
#
#
#

#Step 1: take the input
sentence = input("Enter word(s) to convert to Pig Latin: ")

words = sentence.split()

pigLatin = ""


#Step 2: run through all the words
#nested for loop: outer loop runs through the words and inner loop will
#run through each letter to check if its a vowel or consonant
for word in words:
    if word[0] in 'aeiouy': #checks if first letter is a vowel
        word = f'{word}yay'
    else: #checks for consonants
        index = 0 #counts how many consonants before first vowel
        for letter in word:
            if letter in 'aeiouy': #string is a list of characters
                firstHalf = word[0:index]
                secondHalf = word[index:]
                word = f'{secondHalf}{firstHalf}ay'
                break
            index += 1
            
    pigLatin = f'{pigLatin} {word}'


#Print answer
print(f'In Pig Latin, "{sentence}" is : {pigLatin}')



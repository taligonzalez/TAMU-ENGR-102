# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Guessing Game Lab 10.13
# Date: 22 10 2023
#
#
#
#

#errors:
#value error: strings
#error: floats

#Step 1: get input from user and input validation


def compare_function(number):
    answer = 27
    if number > answer:
        print("\nToo high!")
        return False
    elif number < answer:
        print("\nToo low!")
        return False
    else:
        return True
        

def valid_input(num):
    other_guess = int(num)
    if num == other_guess:
        return True
    else:
        return False

def main(): 
    print("Guess the secret number! Hint: it's an integer between 1 and 100...")
    count = 0
    while True:
        guess = input("What is your guess? ")  
        while True:
            while True:
                try:
                    guess = float(guess)
                except:
                    guess = input("Bad input! Try again: ")
                    count +=1
                    continue
                break
            if valid_input(guess) == False:
                guess = "false guess :)"
                continue
            else:
                break
        if compare_function(guess) == False:
            count += 1
            continue
        else:
            count += 1
            break
   
    if count == 1:
        print(f'You guessed it! It took you {count} guess.')
    else:
        print(f'You guessed it! It took you {count} guesses')
    
  
    
if __name__ == "__main__":
    main()



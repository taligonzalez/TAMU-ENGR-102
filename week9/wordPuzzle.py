# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Lab 8.10- Team
# Date:         15 10 2023
#
#
#
#

def get_valid_letters(letters):
    #Step 1: separate string
    new_string = ""
    for i in letters:
        if i == ",":
            new_string += ""
        elif i == "|":
            new_string += ""
        elif i == " ":
            new_string += ""
        else:
            new_string += i
            
    #Step 2: find the 10 unique letters
    
    final_string = ""
    
    for i in new_string:
        if len(final_string) == 10:
            break
        if i not in final_string:
            final_string += i
        else:
            continue
        
    return final_string
    
 
#print(get_valid_letters("RUE,EAR | RUMORS,UEII  ,UKTR ,EAR ,KEOS,KAIK,USA"))


def is_valid_guess(puzzle_word, guess):
    #Step 1: first requirement: length of 10
    if len(guess) != 10:
        return False
    else:
        #Step 2: second requirement: all in puzzle
        
        for i in guess:
            if i not in puzzle_word:
                return False
            else:
                continue
            
        unique_string = ""
        
        for i in guess:
            if len(unique_string) == 10:
                break
            if i not in unique_string:
                unique_string += i
            else:
                return False
    
    return True
        

#print(is_valid_guess("RUEAMOSIKT", "IMAKE"))


def check_user_guess(divd, quo, divs, rem):
    answer = quo * divs + rem
    if answer == divd:
        return True
    else:
        return False

#print(check_user_guess(2, 1, 1, 1))
#print(check_user_guess(1, 2, 3, 4))


def make_number(word_convert, word_guess):
    #Step 1: typecast to do string concatenation
    num_string = ""

    for i in word_convert:
        num_string += str(word_guess.index(i))
        
    return int(num_string)

#print(make_number("RUE", "TAKEOURSIM"))


def make_numbers(puzzle_string, guess_string):
     new_string2 = ""
     for i in puzzle_string:
         if i == "|":
             new_string2 += ","
         elif i == " ":
             new_string2 += ""
         else:
             new_string2 += i
     #print(new_string2)
     
     new_list = new_string2.split(",")
     
     num_divd = make_number(new_list[2],guess_string)
     num_quo = make_number(new_list[0],guess_string)
     num_divs = make_number(new_list[1],guess_string)
     num_rem = make_number(new_list[-1],guess_string)
     
     return num_divd, num_quo, num_divs, num_rem
  
#print(make_numbers("RUE,EAR | RUMORS,UEII  ,UKTR ,EAR ,KEOS,KAIK,USA", "TAKEOURSIM"))
  




def print_puzzle(puzzle):
    ''' Print puzzle as a long division problem. '''
    puzzle = puzzle.split(',')
    for i in range(len(puzzle)):
        if i == 1:
            print(f'{len(puzzle[i].split("|")[1]) * "_": >16}')
        print(f'{puzzle[i]: >16}')
        if i > 1 and i % 2 == 0:
            print(f"{'-'*len(puzzle[i]): >16}")

def main():
    # The lines below demonstrate what the print_puzzle function outputs.
    puzzle = input("Enter a word arithmetic puzzle: ")
    #puzzle = "RUE,EAR | RUMORS,UEII  ,UKTR ,EAR ,KEOS,KAIK,USA"
    print()
    print_puzzle(puzzle)
    print()
    
    guess_from_user = input("Enter your guess, for example ABCDEFGHIJ: ")
    
    get_valid_letters(puzzle)
    
    
    if is_valid_guess(puzzle, guess_from_user) == False:
        print("Your guess should contain exactly 10 unique letters used in the puzzle.")
    else:
         divd_final, quo_final, divs_final, rem_final = make_numbers(puzzle, guess_from_user)
         
         if not check_user_guess(divd_final, quo_final, divs_final, rem_final):
             print("Try again!")
         else:
             print("Good job!")
    
    

if __name__ == '__main__':
    main()



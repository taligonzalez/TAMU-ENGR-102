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
# Date: 15 10 2023
#
#
#
#


#Step 1: get input from user
time = input("Enter the time: ")
clock_type = int(input("Choose the clock type (12 or 24): "))
special_char = input("Enter your preferred character: ")


#input validation
special_list = ["a", "b", "c", "d", "e", "g", "e", "h", "k", "m", "n", "o", "p", "q", "r", "s", "u", "v", "w", "x", "y", "z", "@", "$", "&", "*", "="]

if special_char != "":
    while special_char not in special_list:
        special_char = input("Character not permitted! Try again: ")


time_separate = time.split(":")
#print(time_separate)



#Step 2: root: clock type
if clock_type == 12:
    if int(time_separate[0]) == 0:
        first_digits = str(int(time_separate[0]) + 12)
        new_time = first_digits + ":" + time_separate[1] + "AM"
    elif int(time_separate[0]) <= 12:
        new_time = time_separate[0] + ":" + time_separate[1] + " AM"
    else:
        #converts military time to normal time
        first_digits = str(int(time_separate[0]) - 12)
        new_time = first_digits + ":" + time_separate[1] + " PM"
else:
    new_time = time_separate[0] + ":" + time_separate[1]
    
new_time_list = list(new_time)
#print(new_time_list)


#stored outputs

colon = [
      [" "],
      [":"],
      [" "],
      [":"],
      [" "]
        ]

a_letter = [
      [" A "],
      ["A A"],
      ["AAA"],
      ["A A"],
      ["A A"]
          ]

p_letter = [
      ["PPP"],
      ["P P"],
      ["PPP"],
      ["P  "],
      ["P  "]
          ]
m_letter = [
      ["M   M"],
      ["MM MM"],
      ["M M M"],
      ["M   M"],
      ["M   M"]
          ]

one = [
       [" 1 "],
       ["11 "],
       [" 1 "],
       [" 1 "],
       ["111"],   
       ]

two = [
       ["222"],
       ["  2"],
       ["222"],
       ["2  "],
       ["222"], 
       ]

three = [
        ["333"],
        ["  3"],
        ["333"],
        ["  3"],
        ["333"]
    ]

four = [
        ["4 4"],
        ["4 4"],
        ["444"],
        ["  4"],
        ["  4"]
        ]

five = [
        ["555"],
        ["5  "],
        ["555"],
        ["  5"],
        ["555"]
        ]

six = [
        ["666"],
        ["6  "],
        ["666"],
        ["6 6"],
        ["666"]
        ]

seven = [
        ["777"],
        ["  7"],
        ["  7"],
        ["  7"],
        ["  7"]
        ]

eight = [
        ["888"],
        ["8 8"],
        ["888"],
        ["8 8"],
        ["888"]
        ]

nine = [
        ["999"],
        ["9 9"],
        ["999"],
        ["  9"],
        ["999"]
        ]

zero = [
        ["000"],
        ["0 0"],
        ["0 0"],
        ["0 0"],
        ["000"]
        ]

one_char = [
       [f" {special_char} "],
       [f"{special_char}{special_char} "],
       [f" {special_char} "],
       [f" {special_char} "],
       [f"{special_char}{special_char}{special_char}"],   
       ]

two_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char}  "],
    [f"{special_char}{special_char}{special_char}"]
    ]

three_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"{special_char}{special_char}{special_char}"]
    ]

four_char = [
    [f"{special_char} {special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"  {special_char}"],
    ]

five_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char}  "],
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"{special_char}{special_char}{special_char}"]
    ]

six_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char}  "],
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"]
    ]

seven_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"  {special_char}"],
    [f"  {special_char}"],
    [f"  {special_char}"]
    ]

eight_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"]
    ]

nine_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    [f"  {special_char}"],
    [f"{special_char}{special_char}{special_char}"]
    ]

zero_char = [
    [f"{special_char}{special_char}{special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char} {special_char}"],
    [f"{special_char}{special_char}{special_char}"],
    ]

time_parts = {
    ":" : colon,
    "1" : one,
    "2" : two,
    "3" : three,
    "4" : four,
    "5" : five,
    "6" : six,
    "7" : seven,
    "8" : eight,
    "9" : nine,
    "0" : zero,
    "A" : a_letter,
    "P" : p_letter,
    "M" : m_letter
    }

char_time_parts = {
    ":" : colon,
    "1" : one_char,
    "2" : two_char,
    "3" : three_char,
    "4" : four_char,
    "5" : five_char,
    "6" : six_char,
    "7" : seven_char,
    "8" : eight_char,
    "9" : nine_char,
    "0" : zero_char,
    "A" : a_letter,
    "P" : p_letter,
    "M" : m_letter
    }

#Step 5: print???

#make a dictionary ¯\_(ツ)_/¯

#use a nested for loop to print out the matrices
print()

if bool(special_char) == True:
    for i in range(5):
        for j in new_time_list:
            if j in char_time_parts.keys():
               if j == new_time_list[-1]:
                   print(*char_time_parts[j][i], end = "")
               else:
                   print(*char_time_parts[j][i], end= " ")
                   continue
        print()
else:
    for i in range(5):
        for j in new_time_list:
            if j in time_parts.keys():
                if j == new_time_list[-1]:
                    print(*time_parts[j][i], end = "")
                else:
                    print(*time_parts[j][i], end= " ")
                    continue
        print()



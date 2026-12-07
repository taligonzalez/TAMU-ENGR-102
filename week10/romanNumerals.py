# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Natalie Gonzalez
# Section:      416-417,516-517
# Assignment:   Roman Numerals Lab 10.14
# Date:         27 10 2023

def is_empty(s):
    return len(s) == 0

def from_roman(roman_numeral):
    '''
    In the Roman numeral system, the symbols I, V, X, L, C, D, and M stand
    respectively for 1, 5, 10, 50, 100, 500, and 1,000 in the Hindu-Arabic
    numeral system.
    A symbol placed after another of equal or greater value
    adds its value.
    A symbol placed before one of greater value subtracts its
    value.
    '''
    symbols = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
   
    if is_empty(roman_numeral):
        return 0
       
    if len(roman_numeral) == 1:
        return symbols[roman_numeral[0]]
   
    symbol = roman_numeral[-1]
    #print(symbol)
    decimal_value = symbols[symbol]
    #print(decimal_value, "\n")
    previous_symbol = symbol
    
    for i in range(1, len(roman_numeral)):
        # print(symbols[roman_numeral[-1-i]])
        # print(previous_symbol)
        
        #for less than   ex: IV
        if symbols[roman_numeral[-1 - i]] < symbols[previous_symbol]:
            decimal_value -= symbols[roman_numeral[-1 - i]]
        #for greater than  ex: VI
        else:
            decimal_value += symbols[roman_numeral[-1 - i]]
            previous_symbol = roman_numeral[-1 - i]
   
    
    return decimal_value
    

#print(from_roman("MCMXVIII"))

def compare_roman_numerals(roman_numeral_1, roman_numeral_2):
    a = from_roman(roman_numeral_1)
    b = from_roman(roman_numeral_2)
    if a < b:
        return -1
    elif a == b:
        return 0
    return 1

#print(compare_roman_numerals("MCCXXXIX", "MCMXVIII"))
   
def main():
    #put in a try and except for the other letters
    try:
        num1 = input("Enter the first Roman numeral: ")
        num2 = input("Enter the second Roman numeral: ")
    except:
        print("You did not enter a valid Roman numeral")
    
    result = compare_roman_numerals(num1, num2)
    if result == -1:
        compare = 'smaller than'
    elif result == 0:
        compare = 'equal to'
    else:
        compare = 'larger than'
    print(f'{num1} is {compare} {num2}')
   
if __name__ == '__main__':
    main()



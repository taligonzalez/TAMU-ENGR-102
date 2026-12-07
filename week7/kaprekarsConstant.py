# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Kaprekars Constant 7.28
# Date: 1 10 2023
#
#
#
#


#Step 1: get input
num = input("Enter a four-digit integer: ")

original = num
count = 0


#deals w/ special cases
while int(num) not in [6174, 0]:
    
    #prevents issue for same digit integers
    print(f"{num} > ", end="")
    
    #adding the leading zeros
    while len(num) < 4:
        num = "0" + num
        
    # ascending, descending
    num = list(num)
    
    num.sort()
    ascending = "".join(num)
    descending = ascending[::-1]
    
    #ints inside for math and cast it as a string to repeat the process
    num = str(int(descending) - int(ascending))
    
    count += 1
    
    
print(num)
print(f"{original} reaches {num} via Kaprekar's routine in {count} iterations")



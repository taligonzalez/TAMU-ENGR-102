# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Boolean Expressions Lab 4A- Team
# Date: 13 09 2023
#
#
#
#

############ Part A ############
'''
a = "f"
b = "f"
c = "t"
'''
a = input("Enter True or False for a: ")
b = input("Enter True or False for b: ")
c = input("Enter True or False for c: ")

#convert strings to booleans
if(a == "True" or a == "T" or a == "t"):
    a = True
elif(a == 'False' or a == "F" or a =="f"):
    a = False
else:
    print("invalid")
    
if(b == "True" or b == "T" or b == "t"):
    b = True
elif(b == 'False' or b == "F" or b =="f"):
    b = False
else:
    print("invalid")

if(c == "True" or c == "T" or c == "t"):
    c = True
elif(c == 'False' or c == "F" or c =="f"):
    c = False
else:
    print("invalid")


############ Part B ############

print(f'a and b and c: {a and b and c}')
print(f'a or b or c : {a or b or c}')
#print(f'(a and b) or c: {(a and b) or c}')
#print(f'a and (b or c): {a and (b or c)}')
#print(f'(a or b) and c: {(a or b) and c}')
#print(f'a or (b and c): {a or (b and c)}')

############ Part C ############

print(f'XOR: {(a and not(b)) or (not(a) and b)}')


#not working
#print(f'Odd number: {not(a and b) and not(c)}')
#print(f'Odd number: {not(a and b) and not(c) or (a and b and c)}')
print(f'Odd number: {(not(a) and not(b) and c) or (not(a) and not(c) and b) or (not(b) and not(c) and a) or (a and b and c)}')

############ Part D ############

print(f'Complex 1: {(not (a and not b) or (not c and b)) and (not b) or (not a and b and not c) or (a and not b)}')
print(f'Complex 2: {(not ((b or not c) and (not a or not c))) or (not (c or not (b and c))) or (a and not c) and (not a or (a and b and c) or (a and ((b and not c) or (not b))))}')
print(f'Simple 1: {not(a) and (b) or not(c and b) and not(b or a and b) and (c or a) and not(b)}')
#print(f'Simple 1: {not(c and b) and not(b or a and b) and not(b)}')
#print(f'Simple 1: {not(a and c and b and b and b or a and b) and (b or c or a)}')
print(f'Simple 2: { (c)  or (b and c and a and c) and not(((b and a or (c) and c and (a or a) and (b and c) or (a and b)) and (c or b)))}')
#print(f'Simple 2: {c  or (b and c and a and c)}')



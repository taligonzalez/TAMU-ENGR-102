# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: 7.27
# Date: 1 10 2023
#
#
#
#


#Step 1: get input from user
numstring = (input("Enter numbers: "))

nums = numstring.split()

#typecast into ints
numints = []

for num in nums:
    numints.append(int(num)) 

#startpoints
#lhs_index, rhs_index = 0, (len(numints)-1)

#sum up until equal
total = 0

for number in numints:
    total += number

#check total for if it is even or odd
#odd total: cannot split evenly
#even: divide total sum by 2

if total % 2 == 1:
    print("Cannot split evenly")
else:
    lhs_list = []
    rhs_list = []
    half = total // 2
    
#for loop: add up numbers until it equals the total sum /2
#add to list
#if it goes past total sum/2, cannot split evenly


#sums
lhs, rhs = 0, 0    
    
for i in range(0, (len(numints) - 1)):
    lhs += numints[i]
    # lhs_list += [numints[i]]
    lhs_list.append(numints[i])
    if lhs == half:
        break
for j in range((len(numints)-1), 0, -1):
    rhs += numints[j]
    rhs_list.append(numints[j])
    if rhs == half:
        break
    
if rhs != half and lhs != half:
    print("Cannot split evenly")
else:
    rhs_list.reverse()    
    print(f'Left: {lhs_list}')
    print(f'Right: {rhs_list}')
    print(f'Both sum to {rhs}')
        


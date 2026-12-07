# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Pixel Painter Lab 11 
# Date: 6 11 2023
#
#
#
#

#Step 1: get user input

shape_file = input('Enter the filename: ')
character = input('Enter a character: ')

#make the files
shape = open(shape_file, 'r')

new_file_name = shape_file[:-4] + ".txt"
shape_write = open(new_file_name, 'w')

print(new_file_name, "created!")



#Step 2: print in new file

lines = shape.readline().strip('\n')

while lines: 
    #this loop will stop at the end of the file
    nums = lines.split(',')
    for i in range(len(nums)):
        if i % 2 == 0:
            shape_write.write(" " * int(nums[i]))
        else:
            shape_write.write(character * int(nums[i]))
            
    shape_write.write('\n')
    
    lines = shape.readline().strip('\n')


shape.close()
shape_write.close()



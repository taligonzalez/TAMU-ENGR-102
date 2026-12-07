# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Barcode Checker Lab 11 
# Date: 5 11 2023
#
#
# 
#

#Step 1: get the file
barcodes_file = input("Enter the name of the file: ")

#files
barcodes_data = open(barcodes_file, 'r')
final_barcodes = open("valid_barcodes.txt", 'w')



#Step 2: iterate through barcodes
count = 0

for barcode in barcodes_data:
    odds = 0
    evens = 0
    for num in range(12):
        if num % 2 == 0:
            odds += int(barcode[num])
        else:
            evens += int(barcode[num])
    
    #math stuff
    evens *= 3
    total = str(evens + odds)
    last_digit = 10 - int(total[-1])
    
    if str(last_digit) == barcode[12]:
        final_barcodes.write(barcode)
        count += 1
    else:
        continue

        
#Step 3: output results
print(f"There are {count} valid barcodes")
           

barcodes_data.close()
final_barcodes.close()


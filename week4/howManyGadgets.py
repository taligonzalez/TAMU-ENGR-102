# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: How Many Gadgets Lab 4.18
# Date: 12 9 2023
#
#
#
# 

x = int(input("Please enter a positive value for day: "))
gadgets1 = 0
gadgets2 = 0
gadgets3 = 0
gadgets50 = 0

if(x < 0):
    print('You entered an invalid number!')
elif(1 <= x <= 10):
    gadgets1 = x * 10
    print(f'The sum total number of gadgets produced on day {x} is {int(gadgets1)}')
    # 10 days -> 100
elif(10 < x < 50):
    gadgets2 =  0.5 * (11 + x) * (x - 10)
    gadgets2 = gadgets2 + 100 #day 10
    print(f'The sum total number of gadgets produced on day {x} is {int(gadgets2)}')
elif(50 <= x < 101):
    #what is full speed
    gadgets50 =  0.5 * (11 + 50) * (50 - 10)
    gadgets3 = (50 * (x - 50)) + gadgets50 + 100
    print(f'The sum total number of gadgets produced on day {x} is {int(gadgets3)}')
else:
    #stops making gadgets
    gadgets50 =  0.5 * (11 + 50) * (50 - 10)
    gadgets4 = (50 * (100 - 50)) + gadgets50 + 100
    print(f'The sum total number of gadgets produced on day {x} is {int(gadgets4)}')



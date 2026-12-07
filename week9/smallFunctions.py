# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Small Functions Lab 9 
# Date: 22 10 2023
#
#
# YOUR CODE HERE (??)
#

from math import *
import math


#Function part A:
def parta(r_sphere, r_hole):
    #4/3pir^3
    sphere = (4/3) * pi * ((r_sphere) ** 3)
    
    height = sqrt((r_sphere ** 2) - (r_hole ** 2))
    total_height = height * 2
    
    cylinder = pi * (r_hole ** 2) * (total_height)
    
    dome_height = r_sphere - height
    domes = (1/6) * pi * dome_height * ((3 * (r_hole ** 2)) + (dome_height ** 2))
    
    total_vol = sphere - cylinder - (2 * domes)
    return total_vol


#Function part B:
    
def partb(n):
    for i in range(1, n, 2):
        #2x + 2 -> x + (x + 2)
        two_nums = 2 * i + 2
        #3x + 6 -> x + (x + 2) + (x + 4)
        three_nums = 3 * i + 6
        if two_nums == n:
            return [i, i + 2]
        elif three_nums == n:
            return [i, i + 2, i + 4]
        elif two_nums > n and three_nums > n:
            return False
        else:
            continue
        


def partc(char, name, company, email):
    #return a single string
    card = ""
    border = ""
    
    max_length = []
    max_length.append(len(name))
    max_length.append(len(company))
    max_length.append(len(email))
    
    maximum = max(max_length) + 4
    
    border = char * (maximum + 2)
    
    half = max(max_length) // 2
    
    centered_name = f"{char}{name:^{maximum}}{char}"
    centered_company = f"{char}{company:^{maximum}}{char}"
    centered_email = f"{char}{email:^{maximum}}{char}"
    card = f"{border}\n{centered_name}\n{centered_company}\n{centered_email}\n{border}"
    return card

print(partc("*","Felix Agreste","Gabriel", "felix.agreste@gmail.com"))



#Function part D:
def partd(num_list):
    num_list.sort()
    minimum = num_list[0]
    maximum = num_list[0]
    count = 0
    for i in num_list:
        count += 1
        if i < minimum:
            minimum = i
        if i > maximum:
            maximum = i
    #print(maximum, minimum)
    
    median = int(len(num_list) / 2)
    
    if count % 2 == 1:
        median_num = num_list[int(median)]
        #print(median_num)
    else:
        median_num = median
        above = num_list[median]
        below = num_list[median - 1]
        median_num = int((above + below) / 2)
        
    #answers = [minimum, median_num, maximum]
    
    return minimum, median_num, maximum

 
def parte(time_list, dist_list):
    time_list.sort()
    
    velocities = []
    #dist/time
    for i in range((len(time_list) - 1)):
        time = time_list[i+1] - time_list[i]
        dist = dist_list[i+1] - dist_list[i]
        delta = dist / time
        print(time, dist, delta)
        velocities.append(delta)
        
    return velocities    

print(parte([0, 1, 2, 3], [0, 1, 4, 9]))
    
    
def partf(number_list):
    #print product of sum of 2027
    
    for element in range(len(number_list)):
        num1 = number_list[element]
        for i in number_list:
            if num1 + i == 2027:
                product = num1 * i
                return product
            else:
                continue
        
        
    return False

    
    
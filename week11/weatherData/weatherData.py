# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Weather Data Lab 11 
# Date: 6 11 2023
#
#
#
#



weather_read = open("WeatherDataCLL.csv", 'r')
weather_read2 = open("WeatherDataCLL.csv", 'r')
   

####Part 1
first_line = weather_read.readline()

# headers = True
maximums = []
minimums = []
for row in weather_read:
    # if headers == True:
    #     headers = False
    #     continue
    
    row = row.strip('\n')
    row = row.split(',')
    if row[5] != '':
        maximums.append(int(row[5]))
    if row[6] != '':
        minimums.append(int(row[6]))
    

print(f'10-year maximum temperature: {max(maximums)} F')
print(f'10-year minimum temperature: {min(minimums)} F')
print()

####Part 2

#Step 1: inputs and print statements
month = input("Please enter a month: ")
year = input("Please enter a year: ")
print()
print('\nFor', month, year + ':')


#Step 2: set up dictionaries and variables

headers = True

months = {
    'January' : 1,
    'February' : 2,
    'March' : 3,
    'April' : 4, 
    'May' : 5,
    'June' : 6,
    'July' : 7,
    'August' : 8,
    'September' : 9,
    'October' : 10, 
    'November' : 11,
    'December' : 12
    }

month_num = months.get(month)

humidity = []
temp = []
wind_speed = []
precip = []


#Step 3: iterate through rows
for section in weather_read2:
    if headers == True:
        headers = False
        continue
    
    section = section.strip('\n')
    section = section.split(',')
    date = section[0].split('/')
    if year == date[2]:
        if date[0] == str(month_num):
            humidity.append(int(section[3]))
            temp.append(float(section[4]))
            wind_speed.append(float(section[1]))
            precip.append(float(section[2]))
        else:
            continue
    else:
        continue
    
    
mean_temp = sum(temp) / len(temp)
mean_humidity = sum(humidity) / len(humidity)
mean_wind_speed = sum(wind_speed) / len (wind_speed)
nonzero_precip = 0
for i in range(len(precip)):
    if float(precip[i]) != 0.0:
        nonzero_precip += 1
    else:
        continue
    
percent_precip = (nonzero_precip / len(precip)) * 100



print(f'Mean average daily temperature: {mean_temp:.1f} F')
print(f'Mean relative humidity: {mean_humidity:.1f}%')
print(f'Mean daily wind speed: {mean_wind_speed:.2f} mph')
print(f'Percentage of days with precipitation: {percent_precip:.1f}%')    


weather_read.close()
weather_read2.close()



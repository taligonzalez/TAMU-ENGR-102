# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: Natalie Gonzalez
# Section: 416-516, 417-517
# Assignment: Plotting Data Lab 12
# Date: 6 11 2023
#
#
#
#

import matplotlib.pyplot as plt

#Step 1: read from file

weather = open('WeatherDataCLL.csv', 'r')

weather_data = weather.readlines()

count_temp = []
count_wind = []
wind = []
precipitation = []
humidity = []
max_temp = []
avg_temp = []

header = True
count = 0
count2 = 0
for line in weather_data:
    if header == True:
        header = False
        continue
    
    line = line.strip('\n').split(',')
    if line[1] != '':
        wind.append(float(line[1]))
        count2 += 1
        count_wind.append(count2)
    if line[5] != '':
        max_temp.append(int(line[5]))
        count += 1
        count_temp.append(count)
    
    if line[2] != '' and line[3] != '':
        precipitation.append(float(line[2]))
        humidity.append(float(line[3]))
        


#Plot 1: linegraph- max temp and wind speed

fig, ax1 = plt.subplots()
ax2 = ax1.twinx()

plt.title('Maximum Temperature and Average Wind Speed', fontsize = 14)
ax1.set_xlabel('Date')
ax1.set_ylabel('Maximum Temperature')
ax1.plot(count_temp, max_temp, 'r', label = 'Max Temp')

ax2.set_ylabel('Wind Speed')
ax2.plot(count_wind, wind, 'b', label = 'Wind Speed')

##
##
##
##FIX THE LEGEND
fig.legend(loc = 'lower left')

fig.tight_layout()
#plt.savefig("line_graph.png")
plt.show()



#Plot 2: histogram- wind speed

plt.figure()
plt.hist(wind, bins = 20, color = 'g', edgecolor = 'k')
plt.title('Histogram of Average Wind Speed', fontsize = 20)
plt.xlabel('Average Wind Speed, mph', fontsize = 12)
plt.ylabel('Number of Days', fontsize = 12)
#plt.savefig('histogram.png')
plt.show()


#Plot 3: scatterplot- precipitation

plt.figure()
plt.title('Precipitation vs Average Relative Humidity', fontsize = 15)
plt.xlabel('Average Relative Humidity (%)')
plt.ylabel('Precipitation (in)')
plt.scatter(humidity, precipitation, color = 'k')
#plt.savefig('scatterplot.png')
plt.show()


#Plot 4: bar graph- temperature and months 

months = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

header = True
#date = []

jan = []
feb = []
mar = []
apr = []
may = []
jun = []
jul = []
aug = []
sep = []
octo = []
nov = []
dec = []


for row in weather_data:
    if header == True:
        header = False
        continue
    
    row = row.split(',')
    
    #date.append(month[0].split('/'))
    date = row[0].split('/')
    month_num = int(date[0])
    
    if row[4] != '':
        if month_num == 1:
            jan.append(int(row[4]))
        if month_num == 2:
            feb.append(int(row[4]))
        if month_num == 3:
            mar.append(int(row[4]))
        if month_num == 4:
            apr.append(int(row[4]))
        if month_num == 5:
            may.append(int(row[4]))
        if month_num == 6:
            jun.append(int(row[4]))
        if month_num == 7:
            jul.append(int(row[4]))
        if month_num == 8:
            aug.append(int(row[4]))
        if month_num == 9:
            sep.append(int(row[4]))
        if month_num == 10:
            octo.append(int(row[4]))
        if month_num == 11:
            nov.append(int(row[4]))
        if month_num == 12:
            dec.append(int(row[4]))

max_months = []
max_months.append(max(jan))
max_months.append(max(feb))  
max_months.append(max(mar))  
max_months.append(max(apr))  
max_months.append(max(may))  
max_months.append(max(jun))
max_months.append(max(jul))
max_months.append(max(aug)) 
max_months.append(max(sep))
max_months.append(max(octo))   
max_months.append(max(nov))
max_months.append(max(dec))

min_months = []
min_months.append(min(jan))
min_months.append(min(feb))  
min_months.append(min(mar))  
min_months.append(min(apr))  
min_months.append(min(may))  
min_months.append(min(jun))
min_months.append(min(jul))
min_months.append(min(aug)) 
min_months.append(min(sep))
min_months.append(min(octo))   
min_months.append(min(nov))
min_months.append(min(dec))

avg_months = []
avg_months.append(sum(jan)/len(jan))
avg_months.append(sum(feb)/len(feb))  
avg_months.append(sum(mar)/len(mar))  
avg_months.append(sum(apr)/len(apr))  
avg_months.append(sum(may)/len(may)) 
avg_months.append(sum(jun)/len(jun))
avg_months.append(sum(jul)/len(jul))
avg_months.append(sum(aug)/len(aug)) 
avg_months.append(sum(sep)/len(sep))
avg_months.append(sum(octo)/len(octo))   
avg_months.append(sum(nov)/len(octo))
avg_months.append(sum(dec)/len(dec))   


plt.figure()
plt.title('Temperature by Month', fontsize = 20)
plt.xlabel('Month', fontsize = 12)
plt.ylabel('Average Temperature (F)', fontsize = 12)
plt.plot(months, min_months, 'b', label = 'low')
plt.plot(months, max_months, 'r', label = 'high')
plt.bar(months, avg_months, color = 'gold')
plt.legend()
#plt.savefig('bar_chart.png')
plt.show()


weather.close()



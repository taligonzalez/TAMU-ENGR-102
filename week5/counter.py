#sex with possible inputs F and M
#age with possible inputs positive integers between 20 and 79, inclusive
#cho (total cholesterol) with possible inputs any positive integers
#smo (smoking status) with possible inputs Y and N
#hdl with possible inputs any positive integers
#sbp (systolic BP) with possible inputs any positive integers
#med (medication status) with possible inputs Y and N
#out (output) as your expected 10-year risk % (use >30 for the last value in the table)

#######Point counter

sex = input('Enter sex, M/F: ').upper()
age = int(input('Enter age: '))
apoints = 0
cho = int(input('Enter cholesterol: '))
cpoints = 0
smoke = input('Do they smoke? Y/N: ').upper()
spoints = 0
hdl = int(input('Enter hdl: '))
hpoints = 0
sbp = int(input('Enter sbp: '))
sbpoints = 0
meds = input('Are they medicated? Y/N: ').upper()
mpoints = 0

risk = ''

#age pts fem

if age >= 20 and age <= 34 and sex == 'F':
    apoints = -7
elif age >= 35 and age <= 39 and sex == 'F':
    apoints = -3
elif age >= 40 and age <= 44 and sex == 'F':
    apoints = 0
elif age >= 45 and age <= 49 and sex == 'F':
    apoints = 3
elif age >= 50 and age <= 54 and sex == 'F':
    apoints = 6
elif age >= 55 and age <= 59 and sex == 'F':
    apoints = 8
elif age >= 60 and age <= 64 and sex == 'F':
    apoints = 10
elif age >= 65 and age <= 69 and sex == 'F':
    apoints = 12
elif age >= 70 and age <= 74 and sex == 'F':
    apoints = 14
elif age >= 75 and age <= 79 and sex == 'F':
    apoints = 16
    
#chol points fem

if cho < 160:
    cpoints = 0
elif cho >= 160 and cho <= 199 and sex == 'F' and age >= 20 and age <= 39:
    cpoints = 4
elif cho >= 160 and cho <= 199 and sex == 'F' and age >= 40 and age <= 49:
    cpoints = 3
elif cho >= 160 and cho <= 199 and sex == 'F' and age >= 50 and age <= 59:
    cpoints = 2
elif cho >= 160 and cho <= 199 and sex == 'F' and age >= 60 and age <= 69:
    cpoints = 1
elif cho >= 160 and cho <= 199 and sex == 'F' and age >= 70 and age <= 79:
    cpoints = 1
    #cho level 3
elif cho >= 200 and cho <= 239 and sex == 'F' and age >= 20 and age <= 39:
    cpoints = 8
elif cho >= 200 and cho <= 239 and sex == 'F' and age >= 40 and age <= 49:
    cpoints = 6
elif cho >= 200 and cho <= 239 and sex == 'F' and age >= 50 and age <= 59:
    cpoints = 4
elif cho >= 200 and cho <= 239 and sex == 'F' and age >= 60 and age <= 69:
    cpoints = 2
elif cho >= 200 and cho <= 239 and sex == 'F' and age >= 70 and age <= 79:
    cpoints = 1
    #cho level 4
elif cho >= 240 and cho <= 279 and sex == 'F' and age >= 20 and age <= 39:
    cpoints = 11
elif cho >= 240 and cho <= 279 and sex == 'F' and age >= 40 and age <= 49:
    cpoints = 8
elif cho >= 240 and cho <= 279 and sex == 'F' and age >= 50 and age <= 59:
    cpoints = 5
elif cho >= 240 and cho <= 279 and sex == 'F' and age >= 60 and age <= 69:
    cpoints = 3
elif cho >= 240 and cho <= 279 and sex == 'F' and age >= 70 and age <= 79:
    cpoints = 2
    #cho level 5
elif cho >= 280 and sex == 'F' and age >= 20 and age <= 39:
    cpoints = 13
elif cho >= 280 and sex == 'F' and age >= 40 and age <= 49:
    cpoints = 10
elif cho >= 280 and sex == 'F' and age >= 50 and age <= 59:
    cpoints = 7
elif cho >= 280 and sex == 'F' and age >= 60 and age <= 69:
    cpoints = 4
elif cho >= 280 and sex == 'F' and age >= 70 and age <= 79:
    cpoints = 2
    

#smoker
if smoke == 'N':
    spoints = 0
elif smoke == 'Y' and sex == 'F' and age >= 20 and age <= 39:
    spoints = 9
elif smoke == 'Y' and sex == 'F' and age >= 40 and age <= 49:
    spoints = 7
elif smoke == 'Y' and sex == 'F' and age >= 50 and age <= 59:
    spoints = 4
elif smoke == 'Y' and sex == 'F' and age >= 60 and age <= 69:
    spoints = 2
elif smoke == 'Y' and sex == 'F' and age >= 70 and age <= 79:
    spoints = 1
    
#hdl
if hdl >= 60 and sex == 'F':
    hpoints = -1
elif hdl >= 50 and hdl <= 59 and sex == 'F':
    hpoints = 0
elif hdl >= 40 and hdl <= 49 and sex == 'F':
    hpoints = 1
elif hdl < 20 and sex == 'F':
    hpoints = 2

#sbp

if sbp < 120:
    sbpoints = 0
elif sbp >=120 and sbp <= 129 and sex == 'F' and meds == 'N':
    sbpoints = 1
elif sbp >=130 and sbp <= 139 and sex == 'F' and meds == 'N':
    spboints = 2
elif sbp >=140 and sbp <= 159 and sex == 'F' and meds == 'N':
    sbpoints = 3
elif sbp >= 160 and sex == 'F' and meds == 'N':
    sbpoints = 4
elif sbp >=120 and sbp <= 129 and sex == 'F' and meds == 'Y':
    sbpoints = 3
elif sbp >=130 and sbp <= 139 and sex == 'F' and meds == 'Y':
    sbpoints = 4
elif sbp >=140 and sbp <= 159 and sex == 'F' and meds == 'Y':
    sbpoints = 5
elif sbp >= 160 and sex == 'F' and meds == 'Y':
    sbpoints = 6
    
point_tot = sbpoints + hpoints + spoints + cpoints + apoints

risk = ''

if point_tot < 9:
    risk = '<1'
elif point_tot == 9:
    risk = 1
elif point_tot == 10:
    risk = 1
elif point_tot == 11:
    risk = 1
elif point_tot == 12:
    risk = 1
elif point_tot == 13:
    risk = 2
elif point_tot == 14:
    risk = 2
elif point_tot == 15:
    risk = 3
elif point_tot == 16:
    risk = 4
elif point_tot == 17:
    risk = 5
elif point_tot == 18:
    risk = 6
elif point_tot == 19:
    risk = 8
elif point_tot == 20:
    risk = 11
elif point_tot == 21:
    risk = 14
elif point_tot == 22:
    risk = 17
elif point_tot == 23:
    risk = 22
elif point_tot == 24:
    risk = 27
elif point_tot >= 25:
    risk = '>30'
    
print(risk)



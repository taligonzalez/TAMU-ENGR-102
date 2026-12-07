# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Mirella Rodriguez
#        Yarely Castillo
#        Natalie Gonzalez
#        Maria Montemayor
# Section: 416-516, 417-517
# Assignment: Make Change Lab 4B- Team
# Date:         13 09 2023
#
#
#
#

pay = float(input('How much did you pay? '))
cost = float(input('How much did it cost? '))
total= pay - cost
print(f'You received ${total:.2f} in change. That is...')
total = round(total,2)
quartercount=0
dimecount=0
nickelcount=0
pennycount=0
while True:
  if total>=.25:
    total -= 0.25
    quartercount+=1

  elif total<.25 and total>=.10:
    total -= 0.10
    dimecount+=1

  elif total<0.10 and total>=.05:
    total -= 0.05
    nickelcount+=1
  elif total >= 0.009:
    total -= 0.01
    pennycount += 1
    # print(pennycount)
  else:
    break
    

    
if quartercount>1:
  print(f'{quartercount} quarters')
elif quartercount==1:
  print(f'{quartercount} quarter')
else:
  x=0

if dimecount>1:
  print(f'{dimecount} dimes')
elif dimecount==1:
  print(f'{dimecount} dime')
else:
  x=0
if nickelcount>1:
  print(f'{nickelcount} nickels')
elif nickelcount==1:
  print(f'{nickelcount} nickel')
else:
  x=0

if pennycount>1:
  print(f'{pennycount} pennies')
elif pennycount==1:
  print(f'{pennycount} penny')



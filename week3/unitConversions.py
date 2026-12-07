# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Natalie Gonzalez
#        Yarely Castillo
#        Mirella Rodriguez
#        Maria Montemayor
# Section: 416-516, 417-517 
# Assignment: Unit Conversions lab 3B- Team
# Date: 6 9 2023
#
#
#
#

user_input = float(input('Please enter the quantity to be converted: '))

def p2nformula(user_input):
  pounds2N = user_input*4.448222
  #pounds to Newtons
  print(f'{user_input:.2f} pounds force is equivalent to {pounds2N:.2f} Newtons')

p2nformula(user_input)

def m2ftformula(user_input):
  meter2ft=user_input*3.28084
  #meter to feet
  print(f'{user_input:.2f} meters is equivalent to {meter2ft:.2f} feet')

m2ftformula(user_input)

def atm2kpaformula(user_input):
  atmosphere2k=user_input*101.325
  #atmospheres to kilopascals
  print(f'{user_input:.2f} atmospheres is equivalent to {atmosphere2k:.2f} kilopascals')

atm2kpaformula(user_input)

def w2btu(user_input):
  watts2btu=user_input*3.412142
  #watts to BTU
  print(f'{user_input:.2f} watts is equivalent to {watts2btu:.2f} BTU per hour')

w2btu(user_input)

def Lps2Gpm(user_input):
  Litersps2Gpm=user_input*15.850323141489
  #Liters per second to Gallons per minute
  print(f'{user_input:.2f} liters per second is equivalent to {Litersps2Gpm:.2f} US gallons per minute')

Lps2Gpm(user_input)

def C2F(user_input):
  Celsius2F=user_input*(9/5)+32
  #Celsius to Fahrenheit
  print(f'{user_input:.2f} degrees Celsius is equivalent to {Celsius2F:.2f} degrees Fahrenheit')

C2F(user_input)



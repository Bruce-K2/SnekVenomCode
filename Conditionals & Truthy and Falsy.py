#Conditionals & Truthy and Falsy
age = 90
height = 54
skinColour = "black"
has_eyes = "true"

if age > height:
    print(f"Lel kokoro: {skinColour}")
elif height > age:
    print(f"Huh hA hade:  {has_eyes}")
else:
    print("huhHa")

"""In Python, every value has an inherent boolean value, or a built-in 
   sense of whether it should be treated as True or False in a logical context"""


global emptyString 
global emptyString_two
global fullString
global numString
emptyString = ""
emptyString_two = ""
fullString = "Ugali and Fih"
numString = ""
num = 34

print(f"This bool is (empty string): {bool(emptyString)}")  #Falsy
print(f"This bool is (fullString):{bool(fullString)}")   #Truthy
print(f"This bool is (numString): {bool(numString)}")    #Falsy
print(f"This bool is (num): {bool(num)}")          #Truthy

"""AND"""
#The 'and' operator takes two operands and returns the first operand if it is falsy; 
#otherwise, it returns the second operand
#Always returns false if there is a falsy value
#Other values, such as non-zero numbers and non-empty strings, are truthy.

#falsy values are:
#  -False
#  -Integer 0
#  -Float 0.0
#  -Empty strings ""
print('\n')
print('"AND" EXAMPLES FOR RECORD')
print('\n')


# Dankuti record
print("Dankuti Record:")
isIn_family = True
is_citizen_ofKenya = False
is_maleBelow_25 = False
print(f"Kenyan Citizen & below25 :{is_citizen_ofKenya and is_maleBelow_25} = Not Funded, poor Dankuti")
print(f"Is in family / Breadwinner: {isIn_family and is_citizen_ofKenya} = Acceptable, 1ETH")
print("\n")


#Olikase record
print("OliKase Record:")
isIn_family = False
is_citizen_ofKenya = True
is_maleBelow_25 = True
print(f"Kenyan Citizen & below25 :{is_citizen_ofKenya and is_maleBelow_25} = funded, 1BTC")
print(f"BreadWinner/ In Family {isIn_family and is_maleBelow_25} = get Laid bruh, 1KSh ")
print('\n')

"""OR"""
#This operator returns the first operand if it is truthy; otherwise, 
# it returns the second operand
#Always returns true if there is truthy value
#Basically opposite of 'and'

#Other values, such as non-zero numbers and non-empty strings, are truthy.

no_ofShoes = 14
nOfShoes_onRack = 60
shoerackSize = "4 pairs per shelf"
isWooden = True   
isMetal = "Steel" #Truthy
flammable = True
cheekyFalsy = ""
print('\n')


print(f"Is it sturdy: {isWooden or isMetal} If so, How many shoes: {nOfShoes_onRack}")
print(f"Is it flammable: {flammable or isWooden}")   #Example 

print('\n')

skibidiToilet = "skibidiToilet"
print(f"Which one is superior:  {emptyString_two or skibidiToilet }") #

print('\n')
"""NOT"""
# It converts truthy values to False and falsy values to True
#Unlike the previous operators we looked at, not always returns True or False.
#


is_admin = True

if not is_admin:
    print('Access denied for non-administrators.') # Access denied for non-administrators.
else:
    print('Welcome, Administrator!')


"""IDENTITY OPERATORS"""
# Identity operators check whether two operands refer to the same object in memory, 
# rather than just comparing their values
# '==' and '!=' compare values, while 'is' and 'is not' compare object identity
# Use equality operators when comparing number or string values.


#You can use 'is None' to check whether a value is missing, 
#or 'is not None' to check whether it is present
response = None


print(response)

if response is None:
    print("No answer given")
else:
    print(f"An answer was given: {response}")


print(f" A check whether there is a value is present using 'is':| {response is not None} ")
print(f" A check whether there is a value is absent using 'isNot None':| {response is None} ")


response1 = False
print(response1 is True)
print(response1 is False)
print(response1 is not None) # 'is it not empty?' - basically the premise of this
print(response1 is None) # 'is it tempty?' - basic premise










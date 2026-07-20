import string

print("\n\n")
print("+==============================================================================+")
print("|              P A S S W O R D   S T R E N G T H   C H E C K E R               |")
print("+==============================================================================+\n")

Password = input("Enter your Password: ")

length = 0
testPassed = 0

upperPresent = "False"
lowerPresent = "False"
numPresent = "False"
charPresent = "False"
aboveSevenLength = "False"
allTrue = "False"

if any(char in string.punctuation for char in Password):
    charPresent = "True "
    testPassed = 1

for c in Password:
    length = length + 1

    if (c.isupper() and upperPresent == "False"):
        upperPresent = "True "
        testPassed = testPassed + 1
    
    if (c.islower() and lowerPresent == "False"):
        lowerPresent = "True "
        testPassed = testPassed + 1

    if(c >= "0" and c <= "9" and numPresent == "False"):
        numPresent = "True "
        testPassed = testPassed + 1

if(length > 7):
    aboveSevenLength = "True "
    testPassed = testPassed + 1

if(testPassed == 5):
    allTrue = "True "

        
print("\n")

print("+==============================================================================+")
print("|                   P A S S W O R D   S T R E N G T H   R E P O R T            |")
print("+==============================================================================+")
print(f"|       [1]   Is the Password length above 8 characters?    {aboveSevenLength}              |")
print(f"|       [2]   Does the Password contain an uppercase character?    {upperPresent}       |")
print(f"|       [3]   Does the Password contain an lowercase character?    {lowerPresent}       |")
print(f"|       [4]   Does the Password contain a Number?    {numPresent}                     |")
print(f"|       [5]   Does the Password contain a Special Character?    {charPresent}          |")
print("+------------------------------------------------------------------------------+")
print(f"|     Test Passed :  {testPassed} / 5                                                     |")
print("+------------------------------------------------------------------------------+")

print("\n\n")
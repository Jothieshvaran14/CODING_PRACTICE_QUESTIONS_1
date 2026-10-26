theStr = 'abcdetedcba'
inputStr = input ("Enter integer: ")
inputInt = int (inputStr)

testStr = theStr

while inputInt >= 0 :
 testStr = testStr[1:-1]
 inputInt = inputInt - 1
testBool = 't' in testStr
print (theStr)# Line 1
print (testStr)# Line 2
print (inputInt)# Line 3
print (testBool)# Line 4

 

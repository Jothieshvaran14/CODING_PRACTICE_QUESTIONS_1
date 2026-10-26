count = 0


num = float(input("Enter a number: "))
if num > 0:
   print("Positive number")
elif num == 0:
   print("Zero")
else:
   print("Negative number")
   

while (num > 0):
  num = num//10
  count = count + 1

print ("Total number of digits : ",count)

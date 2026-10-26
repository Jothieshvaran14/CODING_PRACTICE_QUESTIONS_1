num=int(input("..."))
org=num
rev=0
while num>0:
    digit=num%10
    rev=(rev*10)+digit
    num=int(num/10)
if org == rev:
    print("Yes")

else:
    print("Not")

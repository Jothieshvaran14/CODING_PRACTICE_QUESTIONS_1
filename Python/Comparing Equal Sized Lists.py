l=eval(input("Enter Elements First List"))
m=eval(input("Enter Second List"))

for i in range(len(l)):
    if l[i] != m[i]:
        print(i)
        break
    

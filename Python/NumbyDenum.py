fract=[]
num=eval(input("Enter num"))
denum=eval(input("Enter denum"))

for i in range (len(num)):
    f=num[i]/denum[i]
    fract.append(f)
x=min(fract)
y=fract.index(x)
print("MinValue",x,"is at index",y)

    

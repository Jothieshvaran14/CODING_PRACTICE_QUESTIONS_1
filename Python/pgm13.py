prod=[]
def pusho():
    global prod
    a=int(input('pid'))
    b=input('name')
    c=int(input("price"))
    prod.append({a:[b,c]})
def popo():
    global prod
    if prod==[]:
        print('uf')
    else:
        print(prod.pop(-1),'is deleted')
def peek():
    global prod
    if prod==[]:
        print('uf')
    else:
        print(prod[-1])
def srch():
    global prod
    if prod==[]:
        print('uf')
    else:
        a=int(input('pid'))
        for i in prod:
            for j in i:
                if j==a:
                    print(i)
                    break
def dispo():
    global prod
    if prod==[]:
        print('uf')
    else:
        print(prod[-1],'top')
        for i in range(len(prod)-2,-1,-1):
            print(prod[i])
print('1.push\n2.pop\n3.peek\n4.srch\n5.disp')
while True:
    ch=int(input('eys'))
    if ch==1:pusho()
    elif ch==2:popo()
    elif ch==3:peek()
    elif ch==4:srch()
    elif ch==5:dispo()
    else:break

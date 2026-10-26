prod=[]
def Push():
    global prod
    a=input('pid')
    b=input('pname')
    c=input('price')
    prod.append({a:[b,c]})
def Pop():
    global prod
    if prod!=[]:
        print('deleted ele:',prod.pop())
    else:
        print('underflow')
def Peek():
    if prod!=[]:
        print('last ele:',prod[-1])
    else:
        print('stack is empty')
def Search():
    if prod!=[]:
        a=input('P.id')
        s=0
        for i in prod:
            for j in i:
                if j==a:
                    print(i)
                    s=1
                    break
        if s==0:print('invalid pid')
    else:print('stack is empty')
def Disp():
    if prod!=[]:
        print(prod[-1],'<---Top')
        for i in range(len(prod)-2,-1,-1):
            print(prod[i])
    else:print('stack is empty')
print('1,push\n2.pop\n3.peek\n4.search\n5.display\n6.exit')
while True:
    ch=int(input('EYC(1-6)'))
    if ch==1:Push()
    elif ch==2:Pop()
    elif ch==3:Peek()
    elif ch==4:Search()
    elif ch==5:Disp()
    elif ch==6:break
    else:print('inc input!')
    

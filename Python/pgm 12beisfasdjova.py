emp=[]
def pusho():
    global emp
    a=int(input('emp no.'))
    b=input('name')
    c=input('desig')
    d=int(input('sal'))
    x=(a,b,c,d)
    emp.append(x)
def popo():
    if emp==[]:
        return'undeflow'
    else:
        print(emp.pop(),'deleted')
def peeko():
    if emp==[]:
        return'undeflow'
    else:
        print('last ele',emp[-1])
def dispo():
    if emp==[]:
        return'undeflow'
    else:
        print(emp[-1],'<---TOP')
        for i in range (len(emp)-2,-1,-1
                        print(emp[i])
while True:
    print('1.push\n2.pop\n3.peek\n4.display\n5.exit')
    ch=int(input('eyc'))
    if ch==1:
        pusho()
    elif ch==2:
        popo()
    elif ch==3:
        peeko()
    elif ch==4:
        dispo()
    elif ch==5:
        break
    else:
        ('invalid')

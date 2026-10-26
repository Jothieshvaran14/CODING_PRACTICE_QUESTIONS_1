import pickle as p
import os
def ento():
    f=open('csre1234.dat','ab')
    a=input('enter cid')
    b=input('enter name')
    c=input('enter faculty')
    d=input('enter fee')
    l=[a,b,c,d]
    cors=[]
    cors+=l
    p.dump(cors,f)
    
def searcho():
    f=open('csre1234.dat','rb')
    y=input('enter nameee')
    flag=False
    while True:
        try:
            z = p.load(f)
            if z[1]==y:
                print(z)
                flag=True
        except EOFError:
            break
    if flag==False:
        print('no rec')
    f.close

def delo():
    f=open('csre1234.dat','rb')
    f1=open('temp.dat','wb')
    y=input('cid')
    while True:
        try:
            x=p.load(f)
            if x[0]!=y:
                p.dump(x,f1)
            else:
                print('data deeleld')
        except EOFError:
            break
    f.close()
    f1.close()
    os.remove('csre1234.dat')
    os.rename('temp.dat','csre1234.dat')

def dispo():
    f=open('csre1234.dat','rb')
    while True:
        try:
            x=p.load(f)
            print(x)
        except EOFError:
            break
        
while True:
    print("\n1.Enter Course Details \n2.Search Course Details\n3.Delete Course Details\n4.Display Course Details \n5.Exit")
    ch=int(input("Enter Ur Choice: "))
    if ch==1:ento()
    elif ch==2:searcho()
    elif ch==3:delo()
    elif ch==4:dispo()
    else:
        print("Thank You !!!")
        break
        

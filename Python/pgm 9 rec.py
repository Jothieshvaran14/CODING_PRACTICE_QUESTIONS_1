import pickle as p
import os
def ento():
    f=open('cors1.dat','ab')
    c=[]
    cid=input('cid')
    nm=input('name')
    fc=input('faculty')
    fe=input('fee')
    c=[cid,nm,fc,fe]
    p.dump(c,f)
def sercho(cname):
    f=open('cors1.dat','rb')
    flag=False
    while True:
        try:
            z=p.load(f)
            for i in z:
                if i[1]==cname:
                    print(i)
                    flag=True
        except:
            break
    if flag==False:
        print('no rec')
    f.close()
def delo(coid):
    f=open('cors1.dat','rb')
    f1=open('temp.dat','wb')
    flag=False
    while True:
        try:
            z=p.load(f)
            for i in z:
                if i[0]==coid:
                    flag=True
                else:
                    p.dump(i,f1)
        except:
            break
        if flag==False:
            print('no rec')
    f.close()
    f1.close()
    os.remove("cors1.dat")
    os.rename("temp.dat", "cors1.dat")
def dispo():
    with open("cors1.dat",'rb') as f :
        while True:
            try:
                x=p.load(f)
                print(x)
            except:
                break
ch=0
print("\n1.Enter cors1 Details\n2.Search cors1 Details\n3.Delete cors1 Details\n4.Display cors1 Details \n5.Exit")
while True:
    ch=int(input("Enter Ur Choice: "))
    if ch==1:
        ento()
    elif ch==2:
        cn=input('enter name')
        sercho(cn)
    elif ch==3:
        cod=input('enter id')
        sercho(cod)
    elif ch==4:
        dispo()
    elif ch==5:
        print('ty!!')
        break
    else:
        print('lol')
        

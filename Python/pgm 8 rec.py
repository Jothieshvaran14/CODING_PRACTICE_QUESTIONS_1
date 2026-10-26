import pickle as p
import os
def entcust():
    f=open('cust.dat','ab')
    customer={}
    cn=input('enter name')
    ph=input('enter phno.')
    customer[ph]=cn
    p.dump(customer,f)
    f.close()
def serch(pn):
    f=open('cust.dat','rb')
    flag=False
    while True:
        try:
            x=p.load(f)
            for i in x:
                if i==pn:
                    print('cst name:',x[pn])
                    print('ph no.',pn)
                    flag=True
        except:
            break
    if flag==False:
        print('no rec')
    f.close()
def modifo(pn):
    f=open('cust.dat','rb')
    f1=open('temp.dat','wb')
    found=False
    while True:
        try:
            x=p.load(f)
            for i in x:
                if i == pn:
                    cn = input('Enter New Customer Name:')
                    x[pn]=cn
                    found=True
                    print('modified')
                    p.dump(x,f1)
        except:
            break
    f.close()
    f1.close()
    os.remove('cust.dat')
    os.rename('temp.dat','cust.dat')
def dispo():
    with open('cust.dat','rb') as lol:
        while True:
            try:
                x=p.load(lol)
                for i in x:
                    print(x)
            except:
                break
ch=0
print("\n1.Enter Customer Details \n2.Search Customer Details \n3.Modify Customer Details\n4.Display Customer Details\n5.Exit")
while ch!=5:
    ch=int(input('eyc'))
    if ch==1:
        entcust()
    elif ch==2:
        z=input('enter phno')
        serch(z)
    elif ch==3:
        z=input('enter phno')
        modifo(z)
    elif ch==4:
        dispo()
    elif ch==5:
        print('lolollolololol')
    else:
        print('lol')

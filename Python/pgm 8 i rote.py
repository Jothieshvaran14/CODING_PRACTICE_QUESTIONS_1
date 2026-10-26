import pickle as p,os
f=open('abc.dat','wb+')
custo=dict()
li=[]
def entero(lol):
    k=int(input('ph no'))
    v=input('name')
    lol[k]=v
    p.dump(custo,f)
def searcho(lol):
    i=int(input('phone.'))
    if i in lol:
        print('name',lol[i])
    else:
        print('phone')
def modifyo(lol):
    f1=open('temp.dat','wb+')
    i=int(input('phone'))
    if i in lol:
        n=input('name')
        lol[i]=n
        p.dump(lol,f1)
    elif i not in lol:
        p.dump(lol,f1)
        print('uppudated') 
    else:
        print('invalid')
    f.close()
    os.remove('abc.dat')
    f1.close()
    os.rename('temp.dat','abc.dat')
def displayo(lol):
    f1=open('abc.dat','wb+')
    f1.seek(0)
    print("{ph no.:'name'}")
    while True:
        try:
            l=p.load(f1)
            print(l)
        except:
            break
    f1.close()
print('1.enter\n2.search\n3.modify\n4.displpay\n5.exit')
while True:
    c=int(input('EYC'))
    if c==1:
        entero(custo)
    elif c==2:
        searcho(custo)
    elif c==3:
        modifyo(custo)
    elif c==4:
        displayo(custo)
    elif c==5:
        break
    else:
        print("shit yo'self")

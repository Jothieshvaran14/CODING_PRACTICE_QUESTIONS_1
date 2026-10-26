import pickle as p,os
def entero():
    
    f=open('abc.dat','wb')
    try:
        while True:
            d1={}
            a=int(input('Ph No.'))
            b=input('Name')
            d1[a]=b
            p.dump(d1,f)
            f.close()
    except:
        pass
    f.close()
def searcho():
    f=open('abc.dat','wb')
    a=int(input('Ph nooooo.'))
    while True:
        try:
            x=p.load(f)
            for i in x:
                if i==a:
                    print(x)
        except:
                break
    f.close()
def modo():
    f=open('abc.dat','wb')
    a=int(input('phno.'))
    u=input('naaamee chaning to')
    f1=open('temp.dat','wb')
    try:
        while True:
            x=p.load(f)
            for i in x:
                if i==a:
                    x[i]=u
                    p.dump(x,f1)
    except:
        pass
    f.close()
    f1.close()
    os.remove('abc.dat')
    os.rename('temp.dat','abc.dat')
    print('Mod-fricken-fried')
def displayo():
    f=open('abc.dat','wb')
    try:
        while True:
            x=p.load(f)
            print(x)
    except:
        f.close()
print('1.enter\n2.search\n3.modify\n4.display\n')
while True:
    ch=int(input('Eyc'))
    if ch==1:
        entero()
    elif ch==2:
        searcho()
    elif ch==3:
        modo()
    elif ch==4:
        displayo()
    elif ch==5:
        break
    else:
        print('invalid')

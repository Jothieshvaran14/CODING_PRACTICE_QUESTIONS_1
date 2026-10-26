import pickle as p
f=open('emp.dat','w+')
while True:
    ch=input('enter rec')
    if ch=='y' or ch=='Y':
        n=int(input('enter emp id'))
        en=input('emp name')
        p.dump(n,f)
        p.dump(en,f)
    else:
        break

def delrec (empno):
    f1=open('temp.dat','w')
    try:
        x=p.load(f)
        print(x)
        for i in x:
            if i[0]==empno:
                pass
            else:
                p.dump(i,f1)
    except:
        pass
z=int(input('enter id to delete'))
delrec(z)

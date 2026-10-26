import math as m
import random as r
import statistics as s
def power():
    a,b=float(input('int')),float(input('pow'))
    p=pow(a,b)
    print(p)
def absol():
    x=int(input('no.'))
    print(abs(x))
def divmodo():
    q,w=int(input('num')),int(input('den'))
    print(divmod(q,w))
def matfunc():
    a=float(input('no.'))
    b=float(input('2ndno'))
    x=int(input('no.'))
    y=int(input('2no.'))
    a1,a2,a3=m.floor(a),m.fabs(a),m.gcd(x,y)
    print('floor,fabs,gcd:',a1,a2,a3)
def rando():
    print("randrange(): randrange(1,100,2) :",r.randrange(1,100,2))
    print("randrange(): randrange(100) :",r.randrange(100))
    print("random() :",r.random())
    print("random() :",r.random())
    print ("randint(1,12): ",r.randint(1,12))
def statisto():
    f=eval(input("Enter the list:"))
    a1=s.mean(f)
    print("The mean value is =",a1)
    a2=s.median(f)
    print("The median value is =",a2)
while True:
    print("\n1.Power \n2.Absolute \n3.Divmod\n4. Random\n5. Math \n6.Statisctics \n 7.Exit\n")
    selection=int(input("Enter choice:"))
    if selection==1:power()
    elif selection==2:absol()
    elif selection==3:divmodo()
    elif selection==4:rando()
    elif selection==5:matfunc()
    elif selection==6:statisto()
    else:
        print('pls die')
        break

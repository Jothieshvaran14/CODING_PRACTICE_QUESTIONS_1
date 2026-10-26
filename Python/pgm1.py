def bultino():
    def power():
        a=int(input('Enter Num:'))
        b=int(input('Enter Degeree:'))
        p=pow(a,b)
        print('poweeeeerrrrrr valueee:',p)
    def abslt():
        a=float(input('Enter a NUm:'))
        x=abs(a)
        print('absolute val',x)
    def divmode():
        a=int(input('Enter Number'))
        b=int(input('sec num'))
        x=divmod(a,b)
        print(x)
    print('1.power\n2.absolute\n3.divmod\n6.exit')
    while True:
        ch=int(input('EYC'))
        if ch==1:power()
        elif ch==2:abslt()
        elif ch==3:divmode()
        elif ch==6:break
        else:print("shit yo'self")
import math as m
def matho():
    print('1.fabs\n2.floor\n3.gcd\n4.exit')
    while True:
        ch=int(input('EYC'))
        if ch==1:
            x=float(input('enter num'))
            print(m.fabs(x))
        elif ch==2:
            x=float(input('enter num'))
            print(m.floor(x))
        elif ch==3:
            x=int(input('enter num'))
            y=int(input(' enter num'))
            print(m.gcd(x,y))
        elif ch==4:
            break
        else:
            print('ytfuybhoimkm')
import random as r
def rando():
    print('1.randrange\n2.random\n3.randint\n4.exit')
    while True:
        ch=int(input('EYC'))
        if ch==1:
            x=int(input('ent val'))
            y=int(input('ent val2'))
            print(r.randrange(x,y))
        elif ch==2:
            print(r.random())
        elif ch==3:
            x=int(input('enter a val'))
            y=int(input(' enter a val'))
            print(r.randint(x,y))
        elif ch==4:
            break
        else:
            print('ytfuybhoimkm')
import statistics as s
def stato():
    print('1.mean\n2.median\n3.exit')
    while True:
        ch=int(input('EYC'))
        if ch==1:
            x=eval(input('ent sequence'))
            print(s.mean(x))
        elif ch==2:
            x=eval(input('ent sequence'))
            print(s.median(x))
        elif ch==3:
            break
        else:
            print('ytfuybhoimkm')
while True:
    print('1.bulitin\n2.matho\n3.rando\n4.stato\n5.exit')
    ch=int(input('EYC'))
    if ch==1:
        bultino()
    elif ch==2:
        matho()
    elif ch==3:
        rando()
    elif ch==4:
        stato()
    elif ch==5:
        break
    else:
        print('ytfuybhoimkm')

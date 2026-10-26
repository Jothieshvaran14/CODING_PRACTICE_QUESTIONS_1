import math as m
import statistics as s
import random as r

def powero():
    x=int(input('ento no 1'))
    y=int(input('ento no 1'))
    print(pow(x,y))

def abso():
    x=int(input('ento no 1'))
    print(abs(x))

def divmodo():
    x=int(input('ento no 1'))
    y=int(input('ento no 2'))
    print(divmod(x,y))

def matho():
    x=float(input('ento no 1'))
    print(m.fabs(x))
    z=int(input('ento no 1'))
    y=int(input('ento no 2'))
    print(m.gcd(z,y))
    w=int(input('ento no 1'))
    print(m.floor(w))

def stato():
    x=eval(input('ento list 1'))
    print(s.mean(x))
    print(s.median(x))

def rando():
    print("randrange(1,100,2)",random.randrange(1,100,2))
    print("random:",random.random())
    print ("randint(1,12): ",random.randint(1,12))

while True:
    print("\n1.Power \n2.Absolute \n3.Divmod\n4. Random\n5. Math \n 6.Statisctics \n 7.Exit\n")
    q=int(input("Enter choice:"))
    if q==1:powero() 
    elif q==2:abso() 
    elif q==3:divmodo() 
    elif q==4:rando()
    elif q==5:matho()
    elif q==6:stato()
    else:
        print('THankyou')
        break

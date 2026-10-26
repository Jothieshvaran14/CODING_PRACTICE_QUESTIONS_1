import random as r
eq=[]
oq=[]
def eogen():
    a=r.randrange(2,500)
    if a%2==0:
        eq.append(a)
    else:
        oq.append(a)
def delo():
    if oq!=[]:
        print(oq.pop(0),'deleted')
    else:
        print('underflow')
def srcho():
    if eq==[]:
        print('underflow')
    else:
        b=int(input('enter tah value:'))
        for i in eq:
            if b==i:
                print('val is present')
            else:
                print('val is absent')
def dispo():
    ch=int(input('1.evenq\n2.odd\n3.exit'))
    if ch==1:
        if eq==[]:
            print('undeflow')
        else:
            for i in eq:
                print(i)
    elif ch==2:
        if oq=={}:
            print('uf')
        else:
            for i in oq:
                print(i)
    else:print('invalid')
while True:
    ch=int(input('1.add ele\n2.delete\n3.search\n4.display\n5.exit'))
    if ch==1:
        eogen()
    elif ch==2:
        delo()
    elif ch==3:
        srcho()
    elif ch==4:
        dispo()
    elif ch==5:
        break
    else:
        print('invalid')

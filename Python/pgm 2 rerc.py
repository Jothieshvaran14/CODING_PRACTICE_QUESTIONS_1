def searcho(l):
    x=int(input('enter element'))
    if x in l:
        print('lol')
    else:
        print('not presont')
            
def sumo(l):
    x=0
    for i in l:
        x+=i
    print(x)
    
def deleto(l):
    global L
    l1=[]
    x=int(input('enter no to be deleted'))
    for i in l:
        if i==x:
            pass
        else:
            l1.append(i)
    L=l1

def inserto(l):
    x=int(input('enter no.to be entoed:'))
    p=int(input('ento pos'))
    l2=l[:p-1]
    l2.append(x)
    l3=l[p-1:]
    l=l2+l3
    print(l)

L=eval(input('ento list'))
while True:
    print("1.Search\n2.Sum\n3.Delete\n4.Insert\n5.Exit")
    ch=int(input('enter ur choice'))
    if ch==1:searcho(L)
    elif ch==2:sumo(L)
    elif ch==3:deleto(L)
    elif ch==4:inserto(L)
    else:break

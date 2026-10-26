def searcho(a):
    e=int(input('Enter the no. to be searched'))
    for i in a:
        if i==e:
            print('NO.found')
            break
def sumo(a):
    s=0
    for i in range (len(a)):
        s+=a[i]
    print('sum:',s)
def deleteo(a):
    s=[]
    e=int(input('Enter NO. to be deleted'))
    for i in a:
        if i!=e:
            s.append(i)
        else:
            pass
    print('list after deletion',s)
def inserto(a):
    n=int(input('insert  no.to be inserted'))
    v=int(input('enter
    a.insert(v,n)
    print('list after insertion',a)
while True:
    print('1.search\n2.sum\n3.del\n4.insert')
    ch=int(input('eyc'))
    if ch==1:
        l=list(input('enter a list'))
        searcho(l)
    elif ch==2:
        l=list(input('enter a list'))
        sumo(l)
    elif ch==3:
        l=list(input('enter a list'))
        deleteo(l)
    elif ch==4:
        l=list(input('enter a list'))
        inserto(l)
    elif ch==5:
        break
    else:
        print('invalid')

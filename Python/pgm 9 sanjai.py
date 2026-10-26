print('1.entry\n2.search\n3.deletion\n4.display\n5.exit')
import pickle as p
c=[]
ch=0
while ch!=5:
    ch=int(input("choice:"))
    if ch==1:
        f=open('cors2.dat','wb')
        while True:
            en=input('add or not(y/n)')
            if en=='y' or en=='Y':
                cid=input('cid')
                cn=input('cn')
                fn=input('fn')
                fees=input('fees')
                c.append([cid,cn,fn,fees])
                p.dump(c,f)
            else:
                break
    elif ch==2:
        f=open('cors2.dat','rb')
        cn=input("enter the course name to search fees:")
        try:
            while True:
                x=p.load(f)
                for i in x:
                    if i[1]==cn:
                        print(i[3])
        except EOFError:
            pass
    elif ch==3:
        cid=int(input("enter course id to be deleted:"))
        f=open('cors2.dat','rb')
        l=[]
        try:
            while True:
                q=p.load(f)
                for i in q:
                    if i[0]!=cid:
                        l.append(i)
                    else:
                        pass
        except EOFError:
            pass
        f.close()
        z=open('cors2.dat','wb')
        for i in l:
            p.dump(i,z)
        print(l)
        z.close()
    elif ch==4:
        f=open('cors2.dat','rb')
        try:
            while True:
                lom=p.load(f)
                print(lom)
        except:
            pass
        f.close()
    elif ch==5:
        print("thank you")
        break

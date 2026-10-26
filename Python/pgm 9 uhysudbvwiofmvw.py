import pickle as p,os
def ent():
    f=open('Course.dat','ab')
    c={}
    ID=int(input('ID'))
    cn=input('Course Name')
    fa=input("faculty")
    fe=int(input('fees'))
    c[ID]=[cn,fa,fe]
    p.dump(c,f)
    f.close()
def srh():
    d=[]
    f=open('Course.dat','rb')
    while True:
        try:
            l=p.load(f)
            d.append(l)
        except EOFError:
            break
    x=input('course name')
    for i in d:
        for j in i:
            if i[j][0]==x:
                print(i[j][2])
    f.close()
def mod():
    d=[]
    f=open('Course.dat','rb')
    f1=open('temp.dat','wb')
    while True:
        try:
            l=p.load(f)
            d.append(l)
        except EOFError:
            break
    x=int(input('ID'))
    for i in d:
        if x not in i:
            p.dump(i,f1)
    f.close()
    f1.close()
    os.remove('Course.dat')
    os.rename('temp.dat','Course.dat')
    print('successfully deleted')
def dis():
    f=open('Course.dat','rb')
    d=[]
    print('ID\tCourse name\tfaculty\tfees')
    while True:
        try:
            l=p.load(f)
            for i in l:
                d.append(l)
        except EOFError:
                break
    for i in d:
            for j in i:
                print(j,'\t',i[j][0],'\t\t',i[j][1],'\t',i[j][2])
    f.close()
while True:
    print('1.enter thedata\n2.search\n3.delete\n4.display the record\n5.exit')
    c=int(input('choice'))
    if c==1:
        ent()
    elif c==2:
        srh()
    elif c==3:
        mod()
    elif c==4:
        dis()
    elif c==5:
        break
